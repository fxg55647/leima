"""Capture signature verification and durable single-use server challenges.

An included public key proves possession only, never app/device authenticity.
"""
import base64
import hashlib
import json
import secrets
import sqlite3
import time

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec

DOMAIN = b"leima-capture-receipt-v1\x00"


def verify_receipt(raw: bytes, files: dict[str, bytes]) -> dict:
    try:
        envelope = json.loads(raw)
        if envelope["algorithm"] != "SHA256withECDSA":
            raise ValueError("Unsupported signature algorithm")
        payload_raw = base64.b64decode(envelope["payloadBase64"], validate=True)
        key_raw = base64.b64decode(envelope["publicKeySpkiDerBase64"], validate=True)
        key = serialization.load_der_public_key(key_raw)
        if not isinstance(key, ec.EllipticCurvePublicKey) or key.curve.name != "secp256r1":
            raise ValueError("Capture key must be P-256")
        key.verify(base64.b64decode(envelope["signatureBase64Der"], validate=True),
                   DOMAIN + payload_raw, ec.ECDSA(hashes.SHA256()))
        payload = json.loads(payload_raw)
        if type(payload.get("schemaVersion")) is not int or payload["schemaVersion"] != 1:
            raise ValueError("Unsupported capture receipt version")
        expected = {name: hashlib.sha256(data).hexdigest() for name, data in files.items()}
        if payload.get("files") != expected:
            raise ValueError("Capture receipt does not bind all payload files")
        metadata = json.loads(files["metadata.json"])
        if payload.get("url") != metadata.get("url") or payload.get("appVersion") != metadata.get("appVersion"):
            raise ValueError("Capture receipt metadata mismatch")
        challenge = payload.get("challenge")
        if challenge is not None and (not isinstance(challenge, dict) or
                set(challenge) != {"id", "nonce"} or
                any(not isinstance(v, str) or not 1 <= len(v) <= 128 for v in challenge.values())):
            raise ValueError("Invalid capture challenge")
        return {"signature": "verified", "key_id": hashlib.sha256(key_raw).hexdigest(),
                "challenge": challenge, "app_integrity": "not_verified",
                "device_integrity": "not_verified", "source_origin": "not_verified",
                "key_trust": "self_asserted"}
    except Exception as exc:
        raise ValueError("Invalid capture receipt") from exc


class ChallengeStore:
    """SQLite must live on durable storage shared by all serving processes."""
    def __init__(self, path):
        self.path = str(path)
        with self.connect() as db:
            db.execute("CREATE TABLE IF NOT EXISTS capture_challenges "
                       "(id TEXT PRIMARY KEY, nonce TEXT NOT NULL, owner TEXT NOT NULL, "
                       "expires REAL NOT NULL, package_hash TEXT)")

    def connect(self):
        return sqlite3.connect(self.path, timeout=10)

    def issue(self, owner: str, now=None) -> dict:
        now = time.time() if now is None else now
        challenge = {"id": secrets.token_urlsafe(24), "nonce": secrets.token_urlsafe(32)}
        with self.connect() as db:
            db.execute("DELETE FROM capture_challenges WHERE expires < ?", (now,))
            db.execute("INSERT INTO capture_challenges VALUES (?, ?, ?, ?, NULL)",
                       (challenge["id"], challenge["nonce"], owner, now + 300))
        return {**challenge, "expires_at_unix": now + 300}

    def consume(self, challenge: dict, owner: str, package_hash: str, now=None):
        now = time.time() if now is None else now
        with self.connect() as db:
            cursor = db.execute("UPDATE capture_challenges SET package_hash=? "
                                "WHERE id=? AND nonce=? AND owner=? AND expires>? AND package_hash IS NULL",
                                (package_hash, challenge["id"], challenge["nonce"], owner, now))
            if cursor.rowcount != 1:
                raise ValueError("Challenge expired, consumed or not issued to this caller")


if __name__ == "__main__":
    import argparse
    from pathlib import Path
    import device_capture
    parser = argparse.ArgumentParser(description="Verify a capture signature offline (no attestation or challenge validation)")
    parser.add_argument("package")
    args = parser.parse_args()
    capture = device_capture.parse(Path(args.package).read_bytes())
    if not capture.receipt:
        parser.error("Package has no signed capture receipt")
    print(json.dumps({"package_sha256": capture.package_sha256, "receipt": capture.receipt,
                      "challenge_status": "not_checked_offline"}, indent=2))

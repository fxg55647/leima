import base64
import hashlib
import io
import json
import zipfile
from concurrent.futures import ThreadPoolExecutor

import pytest
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec

from capture_receipt import ChallengeStore, DOMAIN, verify_receipt
from tests.test_device_capture import browser_package


def signed_package(challenge=None, tamper=False):
    with zipfile.ZipFile(io.BytesIO(browser_package())) as archive:
        files = {name: archive.read(name) for name in archive.namelist() if not name.startswith("manifest.")}
    metadata = json.loads(files["metadata.json"])
    payload = json.dumps({"schemaVersion": 1, "files": {n: hashlib.sha256(d).hexdigest() for n, d in files.items()},
                          "url": metadata["url"], "appVersion": metadata["appVersion"], "challenge": challenge}).encode()
    key = ec.generate_private_key(ec.SECP256R1())
    b64 = lambda data: base64.b64encode(data).decode()
    envelope = {"algorithm": "SHA256withECDSA", "payloadBase64": b64(payload),
                "publicKeySpkiDerBase64": b64(key.public_key().public_bytes(serialization.Encoding.DER,
                    serialization.PublicFormat.SubjectPublicKeyInfo)),
                "signatureBase64Der": b64(key.sign(DOMAIN + payload, ec.ECDSA(hashes.SHA256())))}
    receipt = json.dumps(envelope).encode()
    assert verify_receipt(receipt, files)["signature"] == "verified"
    files["capture-receipt.json"] = receipt
    if tamper:
        files["visible-text.txt"] += b" forged"
    manifest = json.dumps({"schemaVersion": 1, "algorithm": "SHA-256", "kind": "browser",
                           "files": {n: hashlib.sha256(d).hexdigest() for n, d in files.items()}}).encode()
    result = io.BytesIO()
    with zipfile.ZipFile(result, "w") as archive:
        for name, data in {**files, "manifest.json": manifest,
                           "manifest.sha256": hashlib.sha256(manifest).hexdigest() + "  manifest.json\n"}.items():
            archive.writestr(name, data)
    return result.getvalue()


def test_signed_capture_and_rehashed_forgery():
    import device_capture
    capture = device_capture.parse(signed_package())
    assert capture.receipt["key_trust"] == "self_asserted"
    assert capture.receipt["app_integrity"] == "not_verified"
    assert "not attested" in device_capture.limits(capture)[2]
    with pytest.raises(device_capture.DeviceCaptureError):
        device_capture.parse(signed_package(tamper=True))


def test_expiry_owner_replay_and_restart(tmp_path):
    path = tmp_path / "challenges.sqlite"
    store = ChallengeStore(path)
    challenge = store.issue("alice", now=100)
    with pytest.raises(ValueError):
        store.consume(challenge, "bob", "package", now=101)
    ChallengeStore(path).consume(challenge, "alice", "package", now=101)
    with pytest.raises(ValueError):
        store.consume(challenge, "alice", "package", now=102)
    expired = store.issue("alice", now=100)
    with pytest.raises(ValueError):
        store.consume(expired, "alice", "package", now=400)


def test_concurrent_consumption_accepts_only_one(tmp_path):
    store = ChallengeStore(tmp_path / "challenges.sqlite")
    challenge = store.issue("alice")
    def consume(_):
        try:
            store.consume(challenge, "alice", "package")
            return True
        except ValueError:
            return False
    with ThreadPoolExecutor(max_workers=4) as executor:
        assert sum(executor.map(consume, range(4))) == 1


def test_verification_api(client, monkeypatch, tmp_path):
    monkeypatch.setenv("LEIMA_MCP_KEYS", "test-capture-key")
    monkeypatch.setenv("LEIMA_CAPTURE_CHALLENGE_DB", str(tmp_path / "challenges.sqlite"))
    headers = {"Authorization": "Bearer test-capture-key"}
    assert client.post("/api/evidence/capture-challenges").status_code == 401
    issued = client.post("/api/evidence/capture-challenges", headers=headers)
    assert issued.status_code == 200
    challenge = {k: issued.json()[k] for k in ("id", "nonce")}
    forged = signed_package(challenge, tamper=True)
    def verify(package):
        return client.post("/api/evidence/capture-verifications", headers=headers,
                           files={"package": ("capture.zip", package, "application/zip")})
    assert verify(forged).status_code == 422
    package = signed_package(challenge)
    response = verify(package)
    assert response.status_code == 200, response.text
    assert response.json()["checks"]["challenge"] == "verified_single_use"
    assert response.json()["checks"]["device_integrity"] == "not_verified"
    assert verify(package).status_code == 422
    assert verify(browser_package()).status_code == 422


def test_unconfigured_storage_fails_closed(client, monkeypatch):
    monkeypatch.setenv("LEIMA_MCP_KEYS", "test-capture-key")
    monkeypatch.delenv("LEIMA_CAPTURE_CHALLENGE_DB", raising=False)
    assert client.post("/api/evidence/capture-challenges",
                       headers={"Authorization": "Bearer test-capture-key"}).status_code == 503

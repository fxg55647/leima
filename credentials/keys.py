"""Offline root-signed rotation log. Each entry commits to the previous entry."""
import hashlib
import json
import re

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric import ec, ed25519

from historical_email_policy import b64url_decode as decode, b64url_encode as encode


def _digest(data):
    return encode(hashlib.sha256(data).digest())


def public_jwk(key):
    if not isinstance(key, ec.EllipticCurvePublicKey) or not isinstance(key.curve, ec.SECP256R1):
        raise ValueError("Expected P-256 public key")
    numbers = key.public_numbers()
    fields = {"crv": "P-256", "kty": "EC",
              "x": encode(numbers.x.to_bytes(32, "big")),
              "y": encode(numbers.y.to_bytes(32, "big"))}
    kid = _digest(json.dumps(fields, sort_keys=True, separators=(",", ":")).encode())
    return dict(fields, kid=kid, alg="ES256", use="sig")


def _entry(issuer, previous, timestamp, action, jwk):
    if not isinstance(issuer, str) or not re.fullmatch(
        r"https://[a-z0-9.-]+(?:/[a-zA-Z0-9_-]+)*/?", issuer
    ):
        raise ValueError("Expected HTTPS issuer")
    if type(timestamp) is not int or timestamp < 0:
        raise ValueError("Expected Unix timestamp")
    return {"type": "LeimaKeyEventV1", "issuer": issuer, "previous": previous,
            "time": timestamp, "action": action, "jwk": jwk}


def _body(entry):
    return json.dumps(entry, sort_keys=True, separators=(",", ":")).encode("ascii")


def verify_history(history, issuer, root: ed25519.Ed25519PublicKey, expected_head):
    """Supply issuer, root and latest digest independently of the untrusted log."""
    if not isinstance(root, ed25519.Ed25519PublicKey) or not isinstance(history, list) or not history:
        raise ValueError("Missing root or history")
    keys, active, head, last = {}, None, None, -1
    for record in history:
        try:
            data, sig = record.split(".")
            raw, signature = decode(data), decode(sig)
            root.verify(signature, raw)
            event = json.loads(raw)
            jwk = event["jwk"]
            x, y = (int.from_bytes(decode(jwk[k]), "big") for k in ("x", "y"))
            key = ec.EllipticCurvePublicNumbers(x, y, ec.SECP256R1()).public_key()
            timestamp, action = event["time"], event["action"]
            canonical = _entry(issuer, head, timestamp, action, public_jwk(key))
            if raw != _body(canonical) or record != encode(raw) + "." + encode(signature):
                raise ValueError("Invalid event or chain")
        except (InvalidSignature, KeyError, TypeError, AttributeError, ValueError, RecursionError) as exc:
            raise ValueError("Invalid key history") from exc
        kid = jwk["kid"]
        if timestamp <= last:
            raise ValueError("Non-increasing event time")
        if action == "rotate" and kid not in keys:
            if active:
                keys[active]["until"] = timestamp
            keys[kid] = dict(jwk=jwk, start=timestamp, until=None, revoked=False)
            active = kid
        elif action == "revoke" and kid in keys and not keys[kid]["revoked"]:
            keys[kid]["revoked"] = True
            if active == kid:
                active = None
        else:
            raise ValueError("Invalid key transition")
        last, head = timestamp, _digest(record.encode("ascii"))
    if head != expected_head:
        raise ValueError("Unexpected history digest")
    return keys


def append_event(history, issuer, root: ed25519.Ed25519PrivateKey, head, timestamp, action, key):
    """Offline only. Return a new log and its digest for independent distribution."""
    if not history and head is not None:
        raise ValueError("Unexpected initial digest")
    raw = _body(_entry(issuer, head, timestamp, action, public_jwk(key)))
    record = encode(raw) + "." + encode(root.sign(raw))
    result = [*history, record]
    digest = _digest(record.encode("ascii"))
    verify_history(result, issuer, root.public_key(), digest)
    return result, digest


def key_at(keys, kid, trusted_time):
    """Use independently established time, never an unverified token timestamp."""
    item = keys.get(kid)
    if (not item or item["revoked"] or type(trusted_time) is not int
            or trusted_time < item["start"]
            or (item["until"] is not None and trusted_time >= item["until"])):
        raise ValueError("Key not trusted at this time")
    return item["jwk"]

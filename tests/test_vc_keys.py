import json

import pytest
from cryptography.hazmat.primitives.asymmetric import ec, ed25519
from fastapi import FastAPI
from fastapi.testclient import TestClient

from credentials.keys import append_event, encode, key_at, public_jwk, verify_history
from credentials.routes import router

ISSUER = "https://leima.example/issuer"


@pytest.fixture
def rotation():
    root = ed25519.Ed25519PrivateKey.generate()
    a, b = [ec.generate_private_key(ec.SECP256R1()).public_key() for _ in range(2)]
    log, head = append_event([], ISSUER, root, None, 10, "rotate", a)
    log, head = append_event(log, ISSUER, root, head, 20, "rotate", b)
    return root, a, b, log, head


def test_offline_rotation_and_compromise(rotation):
    root, a, b, log, head = rotation
    keys = verify_history(log, ISSUER, root.public_key(), head)
    kid = public_jwk(a)["kid"]
    assert key_at(keys, kid, 19) == public_jwk(a)
    assert key_at(keys, public_jwk(b)["kid"], 20) == public_jwk(b)
    for t in (9, 20):
        with pytest.raises(ValueError):
            key_at(keys, kid, t)
    with pytest.raises(ValueError):
        append_event(log, ISSUER, root, head, 30, "rotate", a)
    log, head = append_event(log, ISSUER, root, head, 30, "revoke", a)
    keys = verify_history(log, ISSUER, root.public_key(), head)
    with pytest.raises(ValueError):
        key_at(keys, kid, 19)


def test_reject_rollback_tampering_and_wrong_identity(rotation):
    root, _, _, log, head = rotation
    for bad in ([], log[:1], log[1:], log[::-1], [log[0], log[1] + "A"]):
        with pytest.raises(ValueError):
            verify_history(bad, ISSUER, root.public_key(), head)
    with pytest.raises(ValueError):
        verify_history(log, ISSUER + "2", root.public_key(), head)
    with pytest.raises(ValueError):
        verify_history(log, ISSUER, ed25519.Ed25519PrivateKey.generate().public_key(), head)


def test_discovery(rotation, monkeypatch, tmp_path):
    root, _, b, log, head = rotation
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)
    url = "/.well-known/jwks.json"
    monkeypatch.delenv("VC_HISTORY_FILE", raising=False)
    assert client.get(url).status_code == 404
    path = tmp_path / "history.json"
    path.write_text(json.dumps(log))
    monkeypatch.setenv("VC_HISTORY_FILE", str(path))
    monkeypatch.setenv("VC_ROOT_PUBLIC", encode(root.public_key().public_bytes_raw()))
    monkeypatch.setenv("VC_ISSUER", ISSUER)
    monkeypatch.setenv("VC_HISTORY_HEAD", head)
    assert client.get(url).json() == {"keys": [public_jwk(b)]}
    assert client.get("/.well-known/leima-key-history.json").json() == log
    path.write_text(json.dumps(log[:1]))
    assert client.get(url).status_code == 503

"""Optional read-only discovery endpoints. No signing material on this path."""
import json
import os
import time
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from fastapi import APIRouter, HTTPException

from credentials.keys import decode, verify_history

router = APIRouter()


def _load():
    path = os.getenv("VC_HISTORY_FILE")
    if not path:
        raise HTTPException(404)
    try:
        history = json.loads(Path(path).read_bytes())
        root = Ed25519PublicKey.from_public_bytes(decode(os.environ["VC_ROOT_PUBLIC"]))
        keys = verify_history(history, os.environ["VC_ISSUER"], root, os.environ["VC_HISTORY_HEAD"])
        return history, keys
    except (OSError, KeyError, ValueError, RecursionError) as exc:
        raise HTTPException(503, "Key history unavailable") from exc


@router.get("/.well-known/leima-key-history.json")
def key_history():
    return _load()[0]


@router.get("/.well-known/jwks.json")
def current_keys():
    _, keys = _load()
    now = int(time.time())
    return {"keys": [k["jwk"] for k in keys.values() if not k["revoked"]
                     and k["start"] <= now and (k["until"] is None or now < k["until"])]}

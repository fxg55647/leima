"""LDP 1.2 local encryption and independent provider operations. No network or payments."""
import hashlib
import os
import re
import time
from urllib.parse import urlsplit

from cryptography.exceptions import InvalidSignature, InvalidTag
from cryptography.hazmat.primitives import hpke, hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ed25519, x25519
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from research import ldp

SUITE = hpke.Suite(hpke.KEM.X25519, hpke.KDF.HKDF_SHA256, hpke.AEAD.AES_256_GCM)
DOMAIN = b"Leima-LDP-access-1.2\0"


def _bytes(value, size):
    raw = ldp._decode(value)
    if len(raw) != size:
        raise ValueError("Invalid field length")
    return raw


def _fields(obj, names):
    if not isinstance(obj, dict) or set(obj) != set(names.split()):
        raise ValueError("Unexpected access fields")


def _digest(data):
    return hashlib.sha256(data).digest()


def _id(public):
    der = public.public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    return ldp.encode(_digest(der))


def _proof(key):
    seed = HKDF(algorithm=hashes.SHA256(), length=32, salt=None, info=DOMAIN + b"proof").derive(key)
    return ed25519.Ed25519PrivateKey.from_private_bytes(seed)


def _wrap(key, public, context):
    if not isinstance(public, x25519.X25519PublicKey):
        raise ValueError("Expected X25519 public key")
    return ldp.encode(SUITE.encrypt(key, public, DOMAIN + context))


def validate_box(raw, mode):
    box = ldp._load(raw)
    _fields(box, "preview nonce ciphertext proof slots")
    ldp._decode(box["preview"])
    _bytes(box["nonce"], 12)
    _bytes(box["proof"], 32)
    if len(ldp._decode(box["ciphertext"])) < 16:
        raise ValueError("Missing authentication tag")
    slots = box["slots"]
    if not isinstance(slots, list) or not 1 <= len(slots) <= 32 or (mode != "shared" and len(slots) != 1):
        raise ValueError("Expected one owner or 1–32 shared recipients")
    for slot in slots:
        _bytes(slot, 80)
    return box


def seal(data, metadata, signer, recipients, *, preview=b"", name=None):
    mode = metadata.get("access")
    if mode not in ("private", "shared", "paid"):
        raise ValueError("Choose private, shared or paid")
    key, nonce = os.urandom(32), os.urandom(12)
    ciphertext = AESGCM(key).encrypt(nonce, data, DOMAIN + mode.encode())
    box = {"preview": ldp.encode(preview), "nonce": ldp.encode(nonce),
           "ciphertext": ldp.encode(ciphertext),
           "proof": ldp.encode(_proof(key).public_key().public_bytes_raw()),
           "slots": [_wrap(key, pub, b"slot" + _digest(ciphertext)) for pub in recipients]}
    return ldp.sign(ldp.pack(box), metadata, signer, name=name)


def _resource(record, signer=None):
    info = ldp.verify(record, expected_author=signer)
    mode = info["metadata"].get("access")
    if mode not in ("private", "shared", "paid") or info["revision"]:
        raise ValueError("Expected a standalone sealed resource")
    return info, validate_box(ldp._decode(info["content"]), mode)


def _unlock(record, private, delivery=None):
    info, box = _resource(record)
    if not isinstance(private, x25519.X25519PrivateKey):
        raise ValueError("Expected X25519 private key")
    ciphertext = ldp._decode(box["ciphertext"])
    mode = info["metadata"]["access"]
    context = b"slot" + _digest(ciphertext)
    slots = box["slots"]
    if delivery is not None:
        if mode != "paid":
            raise ValueError("Unexpected delivery")
        context = b"delivery" + bytes.fromhex(info["sha256"])
        slots = [delivery]
    for slot in slots:
        try:
            key = SUITE.decrypt(_bytes(slot, 80), private, DOMAIN + context)
            if _proof(key).public_key().public_bytes_raw() != _bytes(box["proof"], 32):
                continue
            data = AESGCM(key).decrypt(_bytes(box["nonce"], 12), ciphertext, DOMAIN + mode.encode())
            return key, data
        except (ValueError, InvalidTag):
            continue
    raise ValueError("Unable to unlock this resource")


def decrypt(record, private, delivery=None):
    return _unlock(record, private, delivery)[1]


def _paid(record, author):
    _bytes(author, 32)
    info, box = _resource(record, author)
    if info["metadata"]["access"] != "paid":
        raise ValueError("Expected paid resource")
    return info["sha256"], box


def _expiry(value):
    if type(value) is not int or not int(time.time()) < value <= 253402300799:
        raise ValueError("Invalid or expired UTC timestamp")


def _meta(kind, resource, provider):
    return {"type": kind, "resource": resource, "provider": provider}


def authorize(record, owner_private, author_signer, provider_public, provider_encryption, expires):
    """Return a public signed authorization and a separate private HPKE delivery."""
    resource, _ = _paid(record, _id(author_signer.public_key()))
    _expiry(expires)
    key, _ = _unlock(record, owner_private)
    provider = _id(provider_public)
    grant = ldp.sign(ldp.pack({"expires": expires}), _meta("access-grant", resource, provider), author_signer)
    return grant, _wrap(key, provider_encryption, b"delivery" + bytes.fromhex(resource))


def _read(record, meta, signer):
    info = ldp.verify(record, expected_author=signer)
    if info["revision"] or info["metadata"] != meta:
        raise ValueError("Incorrect authorization or resource")
    return ldp._load(ldp._decode(info["content"]))


def _check_terms(terms):
    _fields(terms, "grant price currency endpoint expires")
    _expiry(terms["expires"])
    price = ldp._text(terms["price"])
    if not re.fullmatch(r"(0|[1-9][0-9]{0,11})(\.[0-9]{1,8})?", price) or not price.strip("0."):
        raise ValueError("Expected positive decimal price")
    if not re.fullmatch("[A-Z]{3}", ldp._text(terms["currency"])):
        raise ValueError("Expected three-letter currency")
    endpoint = ldp._text(terms["endpoint"])
    url = urlsplit(endpoint)
    if url.scheme != "https" or not url.hostname or url.username is not None or re.search(r"[\s\\]", endpoint):
        raise ValueError("Expected HTTPS endpoint")
    _ = url.port


def verify_offer(record, offer, author):
    resource, _ = _paid(record, author)
    provider = ldp.verify(offer)["signer"]["key"]
    terms = _read(offer, _meta("access-offer", resource, provider), provider)
    _check_terms(terms)
    grant = _read(terms["grant"], _meta("access-grant", resource, provider), author)
    _fields(grant, "expires")
    _expiry(grant["expires"])
    if terms["expires"] > grant["expires"]:
        raise ValueError("Offer outlives grant")
    return {**terms, "provider": provider, "resource": resource}


def make_offer(record, grant, signer, *, author, price, currency, endpoint, expires):
    resource, _ = _paid(record, author)
    terms = dict(grant=grant, price=price, currency=currency, endpoint=endpoint, expires=expires)
    offer = ldp.sign(ldp.pack(terms), _meta("access-offer", resource, _id(signer.public_key())), signer)
    verify_offer(record, offer, author)
    return offer


def challenge():
    return ldp.encode(os.urandom(32))


def _message(offer, nonce):
    return DOMAIN + b"challenge" + _digest(ldp._decode(offer["body"])) + _bytes(nonce, 32)


def respond(record, offer, author, signer, private, delivery, nonce):
    terms = verify_offer(record, offer, author)
    if terms["provider"] != _id(signer.public_key()):
        raise ValueError("Wrong provider")
    key, _ = _unlock(record, private, delivery)
    proof = _proof(key).sign(_message(offer, nonce))
    return ldp.sign(proof, _meta("access-response", terms["resource"], terms["provider"]), signer)


def check_response(record, offer, author, nonce, response):
    terms = verify_offer(record, offer, author)
    _, box = _paid(record, author)
    info = ldp.verify(response, expected_author=terms["provider"])
    if info["revision"] or info["metadata"] != _meta("access-response", terms["resource"], terms["provider"]):
        raise ValueError("Wrong response")
    public = ed25519.Ed25519PublicKey.from_public_bytes(_bytes(box["proof"], 32))
    try:
        public.verify(_bytes(info["content"], 64), _message(offer, nonce))
    except InvalidSignature as exc:
        raise ValueError("Challenge failed") from exc
    return True


def deliver(record, offer, author, private, delivery, buyer_public):
    """Provider-only operation. Caller must independently authorize payment first."""
    terms = verify_offer(record, offer, author)
    key, _ = _unlock(record, private, delivery)
    return _wrap(key, buyer_public, b"delivery" + bytes.fromhex(terms["resource"]))

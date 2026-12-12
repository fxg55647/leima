"""Local LDP signing, inspection and explicit publication."""
import argparse
import getpass
import json
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import x25519

from research import ldp, ldp_access as access, ldp_reputation as reputation


def _read(path):
    return ldp._load(path.read_bytes())


def _write(path, data):
    with path.open("xb") as out:
        out.write(data)


def _private(path, encrypted):
    password = getpass.getpass("PEM password: ").encode() if encrypted else None
    return serialization.load_pem_private_key(path.read_bytes(), password)


def _public(path):
    return serialization.load_pem_public_key(path.read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    review = commands.add_parser("review", help="Sign a public buyer report for a receipt")
    review.add_argument("--delivery", choices=["received", "missing"], required=True)
    review.add_argument("--decryption", choices=["success", "failed", "untested"], default="untested")
    review.add_argument("--rating", type=int, choices=range(1, 6))
    review.add_argument("--comment", help="Public, optional, up to 256 UTF-8 bytes")
    dispute = commands.add_parser("dispute")
    dispute.add_argument("--reason", choices=reputation.REASONS, required=True)
    resolve = commands.add_parser("resolve")
    resolve.add_argument("--outcome", choices=reputation.OUTCOMES, required=True)
    for action in (review, dispute, resolve):
        action.add_argument("file", type=Path, help="Signed receipt, or dispute for resolve")
        action.add_argument("output", type=Path)
        action.add_argument("--key", type=Path, required=True, help="Buyer signing PEM")
        action.add_argument("--encrypted", action="store_true")
        action.add_argument("--issuer", required=True, help="Independently trusted receipt issuer key ID")
    sign = commands.add_parser("sign")
    sign.add_argument("file", type=Path)
    sign.add_argument("output", type=Path)
    sign.add_argument("--key", type=Path, required=True)
    sign.add_argument("--encrypted", action="store_true")
    sign.add_argument("--name", help="Optional PUBLIC display name")
    sign.add_argument("--original", type=Path)
    sign.add_argument("--recipient", action="append", type=Path, help="X25519 public PEM")
    sign.add_argument("--preview", type=Path, help="Separate PUBLIC preview file")
    generate = commands.add_parser("keygen", help="Create an encrypted X25519 PEM key pair")
    generate.add_argument("secret", type=Path)
    generate.add_argument("public", type=Path)
    grant = commands.add_parser("authorize")
    grant.add_argument("--key", type=Path, required=True, help="Author signing PEM")
    grant.add_argument("--encrypted", action="store_true")
    grant.add_argument("--provider-signing", type=Path, required=True)
    grant.add_argument("--provider-encryption", type=Path, required=True)
    grant.add_argument("--expires", type=int, required=True, help="UTC Unix seconds")
    grant.add_argument("--delivery-out", type=Path, required=True)
    unlock = commands.add_parser("decrypt")
    unlock.add_argument("--delivery", type=Path)
    unlock.add_argument("--expected-author")
    for action in (grant, unlock):
        action.add_argument("file", type=Path)
        action.add_argument("output", type=Path)
        action.add_argument("--secret", type=Path, required=True, help="Encrypted X25519 private PEM")
    for field, option in ldp.MULTI.items():
        sign.add_argument("--" + option, dest=field, action="append", help="Public, repeatable")
    for field in ldp.FIELDS:
        sign.add_argument("--" + field.replace("_", "-"), required=field == "type")
    for action in ("inspect", "publish"):
        command = commands.add_parser(action)
        command.add_argument("file", type=Path)
        command.add_argument("--expected-author")
        if action == "publish":
            command.add_argument("--confirm-public", action="store_true", required=True,
                                 help="Publish all content, including embedded original, permanently")
    args = parser.parse_args()
    if args.action in ("review", "dispute", "resolve"):
        parent = _read(args.file)
        key = _private(args.key, args.encrypted)
        if args.action == "review":
            result = reputation.review(parent, key, args.issuer, delivery=args.delivery,
                                       decryption=args.decryption, rating=args.rating, comment=args.comment)
        elif args.action == "dispute":
            result = reputation.dispute(parent, key, args.issuer, args.reason)
        else:
            result = reputation.resolve(parent, key, args.issuer, args.outcome)
        _write(args.output, ldp.pack(result))
        return
    if args.action == "keygen":
        password = getpass.getpass("New PEM password: ")
        if not password or password != getpass.getpass("Repeat password: "):
            parser.error("Passwords must match and be nonempty")
        secret = x25519.X25519PrivateKey.generate()
        _write(args.secret, secret.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                                                 serialization.BestAvailableEncryption(password.encode())))
        _write(args.public, secret.public_key().public_bytes(serialization.Encoding.PEM,
                                                            serialization.PublicFormat.SubjectPublicKeyInfo))
        return
    if args.action in ("authorize", "decrypt"):
        record = _read(args.file)
        secret = _private(args.secret, True)
        if args.action == "decrypt":
            ldp.verify(record, expected_author=args.expected_author)
            delivery = args.delivery.read_text(encoding="ascii").strip() if args.delivery else None
            _write(args.output, access.decrypt(record, secret, delivery))
        else:
            grant, delivery = access.authorize(record, secret, _private(args.key, args.encrypted),
                                               _public(args.provider_signing), _public(args.provider_encryption),
                                               args.expires)
            _write(args.output, ldp.pack(grant))
            _write(args.delivery_out, delivery.encode("ascii"))
        return
    if args.action == "sign":
        if args.file.samefile(args.key):
            parser.error("Input cannot be the signing key")
        key = _private(args.key, args.encrypted)
        meta = {k: getattr(args, k) for k in (*ldp.FIELDS, *ldp.MULTI) if getattr(args, k) is not None}
        if meta.get("access", "public") == "public":
            if args.recipient or args.preview:
                parser.error("Specify --access private, shared or paid for encryption")
            first = _read(args.original) if args.original else None
            record = ldp.sign(args.file.read_bytes(), meta, key, name=args.name, original=first)
        else:
            if args.original or not args.recipient:
                parser.error("Sealed records require --recipient and cannot embed originals")
            if args.preview and (args.preview.samefile(args.key) or args.preview.samefile(args.file)):
                parser.error("Preview must be separate from the key and protected content")
            preview = args.preview.read_bytes() if args.preview else b""
            data = args.file.read_bytes()
            if preview and (preview == data or b"PRIVATE KEY-----" in preview):
                parser.error("Unsafe public preview")
            record = access.seal(data, meta, key, [_public(p) for p in args.recipient],
                                 preview=preview, name=args.name)
        _write(args.output, ldp.pack(record))
    else:
        record = ldp._load(args.file.read_bytes())
    info = ldp.verify(record, expected_author=getattr(args, "expected_author", None))
    info.pop("content")
    print(json.dumps({**info, "tags": ldp.tags(record)}, indent=2, ensure_ascii=False))
    if args.action == "publish":
        from main import _irys_upload, IRYS_GATEWAY
        print(IRYS_GATEWAY + "/" + ldp.publish(record, _irys_upload))


if __name__ == "__main__":
    main()

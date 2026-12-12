import time
import pytest
from cryptography.hazmat.primitives.asymmetric import ed25519, x25519
from research import ldp, ldp_access as a


def signing():
    return ed25519.Ed25519PrivateKey.generate()


def encryption():
    return x25519.X25519PrivateKey.generate()


@pytest.mark.parametrize("mode", ["shared", "private", "paid"])
def test_access(mode):
    owner, other = encryption(), encryption()
    recipients = [owner.public_key()]
    if mode == "shared":
        recipients.append(other.public_key())
    record = a.seal(b"hidden", {"access": mode, "type": "research-release"},
                    signing(), recipients, preview=b"visible")
    info = ldp.verify(record)
    assert ldp.encode(b"hidden") not in info["content"]
    assert a.decrypt(record, owner) == b"hidden"
    assert ldp.tags(record)["Access"] == mode
    if mode == "private":
        with pytest.raises(ValueError, match="local only"):
            ldp.publish(record, lambda *_: pytest.fail())
    if mode == "shared":
        assert a.decrypt(record, other) == b"hidden"
    with pytest.raises(ValueError):
        a.decrypt(record, encryption())
    with pytest.raises(ValueError):
        ldp.sign(b"plaintext", info["metadata"], signing())


def test_independent_provider(monkeypatch):
    author, seller = signing(), signing()
    owner, provider, buyer = encryption(), encryption(), encryption()
    record = a.seal(b"data", {"type": "research-release", "access": "paid"}, author,
                    [owner.public_key()], preview=b"sample")
    ident = ldp.verify(record)["author"]["key"]
    expires = int(time.time()) + 500
    grant, wrapped = a.authorize(record, owner, author, seller.public_key(), provider.public_key(), expires)
    terms = dict(author=ident, price="0.05", currency="EUR", endpoint="https://example.org", expires=expires)
    offer = a.make_offer(record, grant, seller, **terms)
    assert ldp.tags(offer)["Resource-SHA256"] == ldp.verify(record)["sha256"]
    assert a.verify_offer(record, offer, ident)["price"] == "0.05"
    monkeypatch.setattr(ldp, "fetch", {"resource": record, "offer": offer}.__getitem__)
    params = dict(resource_tx="resource", offer_tx="offer", expected_author=ident)
    nonce = ldp.call("verify_access_offer", params)["nonce"]
    response = a.respond(record, offer, ident, seller, provider, wrapped, nonce)
    assert a.check_response(record, offer, ident, nonce, response)
    assert ldp.call("check_access_response", dict(params, nonce=nonce,
                                                  response=ldp.pack(response).decode()))["proof_valid"]
    delivery = a.deliver(record, offer, ident, provider, wrapped, buyer.public_key())
    assert a.decrypt(record, buyer, delivery) == b"data"
    with pytest.raises(ValueError):
        a.decrypt(record, buyer, wrapped)
    with pytest.raises(ValueError):
        a.check_response(record, offer, ident, a.challenge(), response)
    with pytest.raises(ValueError):
        a.make_offer(record, grant, signing(), **terms)
    for invalid in (dict(price="0"), dict(expires=expires+1), dict(endpoint="http://example.org")):
        with pytest.raises(ValueError):
            a.make_offer(record, grant, seller, **{**terms, **invalid})
    other = a.seal(b"new", {"type":"research-release", "access":"paid"}, author, [owner.public_key()])
    with pytest.raises(ValueError):
        a.verify_offer(other, offer, ident)
    monkeypatch.setattr(a.time, "time", lambda: expires)
    with pytest.raises(ValueError):
        a.verify_offer(record, offer, ident)


def test_cli_provider_exchange(tmp_path, monkeypatch, capsys):
    import sys
    from cryptography.hazmat.primitives import serialization as s
    from research import ldp_cli

    def run(*args):
        monkeypatch.setattr(sys, "argv", ["ldp", *args])
        ldp_cli.main()

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(ldp_cli.getpass, "getpass", lambda _: "test-only")
    author, seller = signing(), signing()
    (tmp_path / "sign.pem").write_bytes(author.private_bytes(s.Encoding.PEM, s.PrivateFormat.PKCS8, s.NoEncryption()))
    (tmp_path / "seller.pub").write_bytes(seller.public_key().public_bytes(s.Encoding.PEM, s.PublicFormat.SubjectPublicKeyInfo))
    for who in ("owner", "seller", "buyer"):
        run("keygen", who + ".pem", who + ".enc.pub")
    (tmp_path / "source").write_bytes(b"SECRET DATA")
    (tmp_path / "sample").write_bytes(b"abstract")
    run("sign", "source", "record", "--key", "sign.pem", "--type", "research-release",
        "--preview", "sample", "--access", "paid", "--recipient", "owner.enc.pub")
    record = ldp_cli._read(tmp_path / "record")
    assert ldp._decode(ldp.verify(record)["preview"]) == b"abstract"
    assert b"SECRET DATA" not in ldp._decode(ldp.verify(record)["content"])
    expiry = int(time.time()) + 600
    run("authorize", "record", "grant", "--key", "sign.pem", "--secret", "owner.pem",
        "--provider-signing", "seller.pub", "--provider-encryption", "seller.enc.pub",
        "--expires", str(expiry), "--delivery-out", "wrapped")
    grant = ldp_cli._read(tmp_path / "grant")
    ident = ldp.verify(record)["author"]["key"]
    offer = a.make_offer(record, grant, seller, author=ident, price="0.05", currency="EUR",
                         endpoint="https://example.org", expires=expiry)
    delivery = a.deliver(record, offer, ident, ldp_cli._private(tmp_path / "seller.pem", True),
                         (tmp_path / "wrapped").read_text(), ldp_cli._public(tmp_path / "buyer.enc.pub"))
    (tmp_path / "delivery").write_text(delivery)
    run("decrypt", "record", "result", "--secret", "buyer.pem", "--delivery", "delivery",
        "--expected-author", ident)
    assert (tmp_path / "result").read_bytes() == b"SECRET DATA"
    assert "SECRET DATA" not in capsys.readouterr().out

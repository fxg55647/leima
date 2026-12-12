import json

import pytest
from cryptography.hazmat.primitives.asymmetric import ec, ed25519
from fastapi.testclient import TestClient

import main
from research import ldp

META = {"type": "research-citation", "research_id": "demo", "version": "1", "citation_id": "C1"}


@pytest.mark.parametrize("key", [ed25519.Ed25519PrivateKey.generate(), ec.generate_private_key(ec.SECP256R1())])
def test_private_by_default(key):
    record = ldp.sign(b"test", META, key)
    info = ldp.verify(record)
    assert set(info["author"]) == {"key"}
    assert "name" not in json.loads(ldp._decode(record["body"]))
    assert info["author"]["key"] == ldp.tags(record)["Author-Key"]
    with pytest.raises(ValueError):
        ldp.verify(record, expected_author="wrong")
    with pytest.raises(ValueError):
        ldp.sign(b"test", META, key, name=" ")
    with pytest.raises(ValueError):
        ldp.sign(b"test", dict(META, name="implicit"), key)


def test_revision_and_tamper():
    first = ldp.sign(b"first", META, ed25519.Ed25519PrivateKey.generate(), name="Alias")
    editor = ec.generate_private_key(ec.SECP256R1())
    second = ldp.sign(b"second", dict(META, version="2"), editor, original=first)
    info = ldp.verify(second, expected_author=ldp.tags(first)["Author-Key"])
    assert info["author"]["name"] == "Alias"
    assert info["author"]["key"] != info["signer"]["key"]
    assert "name" not in info["signer"]
    assert "Alias" not in str(ldp.tags(second))
    with pytest.raises(ValueError):
        ldp.sign(b"x", dict(META, research_id="other"), editor, original=first)
    with pytest.raises(ValueError):
        ldp.sign(b"x", META, editor, original=second)
    body = json.loads(ldp._decode(first["body"]))
    for field, value in (("name", "fake"), ("content", "WA")):
        changed = dict(first, body=ldp.encode(ldp.pack(dict(body, **{field: value}))))
        with pytest.raises(ValueError, match="signature"):
            ldp.verify(changed)


def test_discovery_and_mock_roundtrip(monkeypatch):
    client = TestClient(main.app)
    assert client.get("/.well-known/leima.json").json() == ldp.discovery()
    assert client.get(ldp.discovery()["schema"]).json()["title"].endswith("1")
    record = ldp.sign(b"demo", META, ed25519.Ed25519PrivateKey.generate())
    raw, mime, tags = ldp.publish(record, lambda *args: args)
    assert tags["App-Name"] == "Leima" and mime == "application/json"
    tx = "a" * 43

    def response(data):
        result = ldp.requests.Response()
        result.status_code = 200
        result._content = data
        result._content_consumed = True
        return result

    def post(url, **kwargs):
        variables = kwargs["json"]["variables"]
        assert variables["after"] == "cursor"
        assert {"name": "Author-Key", "values": [tags["Author-Key"]]} in variables["tags"]
        return response(b'{"data":{"transactions":{"edges":[]}}}')

    monkeypatch.setattr(ldp.requests, "post", post)
    monkeypatch.setattr(ldp.requests, "get", lambda url, **kw: response(raw))
    assert not ldp.search(author_key=tags["Author-Key"], after="cursor")["verified"]
    assert main._mcp_call_tool("get_leima_record", {"tx_id": tx})["record"] == record
    result = main._mcp_call_tool("verify_leima_record", {"tx_id": tx, "expected_author": tags["Author-Key"]})
    assert result["author_key_pinned"] and not result["publisher_verified"]
    with pytest.raises(ValueError):
        ldp.fetch("../x")

def test_cli_local(monkeypatch, tmp_path, capsys):
    import sys
    from cryptography.hazmat.primitives import serialization
    from research import ldp_cli

    key = ed25519.Ed25519PrivateKey.generate()
    pem = tmp_path / "key.pem"
    pem.write_bytes(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                                      serialization.NoEncryption()))
    source = tmp_path / "private-filename"
    source.write_bytes(b"demo")
    output = tmp_path / "demo.json"
    monkeypatch.setattr(sys, "argv", ["ldp", "sign", str(source), str(output), "--key", str(pem),
                                      "--type", "research-release", "--language", "fi",
                                      "--keyword", "Evoluutio", "--keyword", "Puolustus",
                                      "--concept", "https://example.org/Q1"])
    ldp_cli.main()
    signed = capsys.readouterr().out
    assert json.loads(signed)["tags"]["Keyword"] == ["evoluutio", "puolustus"]
    assert "private-filename" not in signed and "name" not in signed
    monkeypatch.setattr(sys, "argv", ["ldp", "inspect", str(output)])
    ldp_cli.main()
    assert capsys.readouterr().out == signed


def test_indexed_revision(monkeypatch):
    from unittest.mock import MagicMock

    key = ed25519.Ed25519PrivateKey.generate()
    original = ldp.sign(b"old", META, key)
    assert "Keyword" not in ldp.tags(original)
    meta = dict(META, language="fi-FI", keywords=["Ääni", "Natural  Selection"],
                concepts=["https://example.org/Q1", "http://example.org/Q2"])
    record = ldp.sign(b"new", meta, key, original=original)
    assert ldp.verify(record)["metadata"] == meta
    builder = MagicMock()
    builder.wallet.return_value = builder.network.return_value = builder.rpc_url.return_value = builder
    monkeypatch.setattr(main, "Builder", lambda *_: builder)
    ldp.publish(record, main._irys_upload)
    pairs = builder.build.return_value.upload.call_args.args[1]
    assert [v for k, v in pairs if k == "Keyword"] == ["ääni", "natural selection"]
    assert [v for k, v in pairs if k == "Concept"] == meta["concepts"]
    assert ("Language", "fi-fi") in pairs
    with pytest.raises(ValueError, match="exceed"):
        main._irys_upload(b"", "application/json", {"Keyword": ["x" * 256] * 16})
    post = MagicMock()
    monkeypatch.setattr(ldp.requests, "post", post)
    monkeypatch.setattr(ldp, "_response", lambda _: {"data": {"transactions": {}}})
    main._mcp_call_tool("search_leima_records", {"keyword": " ÄÄNI ", "language": "fi-FI",
                                                "concept": meta["concepts"][0]})
    for tag in post.call_args.kwargs["json"]["variables"]["tags"]:
        assert (tag["name"], tag["values"][0]) in pairs
    body = json.loads(ldp._decode(record["body"]))
    body["metadata"]["keywords"][0] = "changed"
    with pytest.raises(ValueError, match="signature"):
        ldp.verify(dict(record, body=ldp.encode(ldp.pack(body))))


@pytest.mark.parametrize("bad", [
    {"keywords": "word"}, {"keywords": [""]}, {"keywords": ["A", "a"]},
    {"keywords": ["word"] * 17}, {"concepts": ["file:///tmp"]},
    {"concepts": ["https://user@example.com"]}, {"language": "not a code"},
])
def test_invalid_subjects(bad):
    with pytest.raises(ValueError):
        ldp.sign(b"x", dict(META, **bad), ed25519.Ed25519PrivateKey.generate())

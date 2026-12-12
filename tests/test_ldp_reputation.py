import os
import sys
import time

import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from research import ldp, ldp_cli, ldp_reputation as rep
from research.ldp_access import _id


def kid(key):
    return _id(key.public_key())


@pytest.fixture
def sale():
    issuer, provider, buyer = [Ed25519PrivateKey.generate() for _ in range(3)]
    data = dict(provider=kid(provider), resource="a"*64, buyer=kid(buyer),
                purchase=ldp.encode(os.urandom(32)), paid_at=int(time.time()) - 1)
    return issuer, provider, buyer, data, rep.issue_receipt(issuer, **data)


def test_purchase_history(sale):
    issuer, provider, buyer, data, receipt = sale
    args = kid(provider), kid(issuer)
    review = rep.review(receipt, buyer, kid(issuer), delivery="missing", rating=1)
    dispute = rep.dispute(receipt, buyer, kid(issuer), "missing")
    resolution = rep.resolve(dispute, buyer, kid(issuer), "refunded")
    assert ldp.tags(review)["Access-History"] == "1"
    result = rep.summarize([review, receipt, dispute, review], *args)
    assert result["observed_purchases"] == result["reviews"] == result["open_disputes"] == 1
    assert result["buyer_reported_missing"] == 1
    result = rep.summarize([resolution, review], *args)
    assert result["resolved_disputes"] == 1 and not result["open_disputes"]
    assert result["history"][0]["resolution"] == "refunded"
    second = rep.review(receipt, buyer, kid(issuer), delivery="received", decryption="success")
    for pair in ([second, review], [review, second]):
        result = rep.summarize(pair, *args)
        assert not result["reviews"] and result["conflicting_purchases"] == [data["purchase"]]


def test_wrong_roles_and_tampering(sale):
    issuer, provider, buyer, data, receipt = sale
    fake = Ed25519PrivateKey.generate()
    with pytest.raises(ValueError):
        rep.issue_receipt(provider, **data)
    with pytest.raises(ValueError):
        rep.review(receipt, fake, kid(issuer), delivery="received")
    dispute = rep.dispute(receipt, buyer, kid(issuer), "missing")
    with pytest.raises(ValueError):
        rep.resolve(dispute, provider, kid(issuer), "delivered")
    with pytest.raises(ValueError):
        rep.verify_event(dispute, kid(fake))
    with pytest.raises(ValueError):
        rep.verify_event(dispute, kid(issuer), kid(fake))
    false_receipt = rep.issue_receipt(fake, **data)
    review = rep.review(receipt, buyer, kid(issuer), delivery="received", decryption="success", rating=5)
    altered = dict(review, signature=receipt["signature"])
    result = rep.summarize([altered, false_receipt, {}, review], kid(provider), kid(issuer))
    assert result["rejected"] == 3 and result["buyer_reported_decrypted"] == 1


@pytest.mark.parametrize("bad", [{"rating":0}, {"rating":True}, {"rating":6}, {"comment":"x"*257},
                                 {"decryption":"success"}])
def test_bad_review(sale, bad):
    issuer, _, buyer, _, receipt = sale
    with pytest.raises(ValueError):
        rep.review(receipt, buyer, kid(issuer), delivery="missing", **bad)


def test_mcp_history(sale, monkeypatch):
    issuer, provider, buyer, data, receipt = sale
    report = rep.review(receipt, buyer, kid(issuer), delivery="received", decryption="failed")
    def search(**kwargs):
        assert kwargs == dict(provider=kid(provider), history="1", after="previous")
        return {"transactions":{"pageInfo":{"hasNextPage": True}, "edges":[
            {"node":{"id": tx}, "cursor": tx} for tx in ("a", "b", "c")]}}
    def fetch(tx):
        if tx == "b":
            raise ValueError()
        return report if tx == "a" else receipt
    monkeypatch.setattr(ldp, "search", search)
    monkeypatch.setattr(ldp, "fetch", fetch)
    result = ldp.call("get_provider_reputation", dict(provider=kid(provider), trusted_issuer=kid(issuer),
                                                     after="previous"))
    assert result["unavailable"] == ["b"] and result["next_cursor"] == "c"
    assert result["buyer_reported_failed"] == result["observed_purchases"] == 1


def test_cli(sale, tmp_path, monkeypatch):
    issuer, _, buyer, _, receipt = sale
    monkeypatch.chdir(tmp_path)
    (tmp_path/"buyer.pem").write_bytes(buyer.private_bytes(serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
    (tmp_path/"receipt").write_bytes(ldp.pack(receipt))
    for args in (["review","receipt","feedback","--delivery","missing"],
                 ["dispute","receipt","claim","--reason","missing"],
                 ["resolve","claim","closed","--outcome","refunded"]):
        monkeypatch.setattr(sys,"argv",["ldp", *args, "--key","buyer.pem","--issuer",kid(issuer)])
        ldp_cli.main()
    event = rep.verify_event(ldp_cli._read(tmp_path/"closed"), kid(issuer))
    assert event["resolution"] == "refunded"

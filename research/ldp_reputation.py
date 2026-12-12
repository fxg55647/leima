"""LDP 1.3. Independently issued purchase attestations and buyer-signed history."""
import time
from collections import defaultdict

import requests
from cryptography.exceptions import UnsupportedAlgorithm

from research import ldp
from research.ldp_access import _bytes, _fields, _id, _meta

RECEIPT = "access-receipt"
REVIEW = "access-review"
DISPUTE = "access-dispute"
RESOLUTION = "access-resolution"
KINDS = (RECEIPT, REVIEW, DISPUTE, RESOLUTION)
OUTCOMES = ("delivered", "refunded", "withdrawn")
REASONS = ("missing", "decryption-failed", "wrong-content", "other")


def issue_receipt(issuer_key, *, provider, resource, buyer, purchase, paid_at):
    """External issuer only. Confirm payment and assign a stable random ID before calling."""
    data = {"buyer": buyer, "purchase": purchase, "paid_at": paid_at}
    record = ldp.sign(ldp.pack(data), _meta(RECEIPT, resource, provider), issuer_key)
    verify_event(record, _id(issuer_key.public_key()))
    return record


def _parse(record):
    info = ldp.verify(record)
    meta = info["metadata"]
    _fields(meta, "type resource provider")
    if info["revision"] or meta["type"] not in KINDS or "name" in info["signer"]:
        raise ValueError("Expected standalone pseudonymous history record")
    return meta, info["signer"]["key"], ldp._load(ldp._decode(info["content"]))


def _validate_review(data):
    if not isinstance(data, dict) or set(data) - {"delivery", "decryption", "rating", "comment"}:
        raise ValueError("Unexpected review field")
    allowed = {"received": ("success", "failed", "untested"), "missing": ("untested",)}
    if data.get("decryption") not in allowed.get(data.get("delivery"), ()):
        raise ValueError("Inconsistent delivery and decryption report")
    if "rating" in data and (type(data["rating"]) is not int or not 1 <= data["rating"] <= 5):
        raise ValueError("Expected integer rating from 1 to 5")
    if "comment" in data:
        ldp._text(data["comment"])


def verify_event(record, trusted_issuer, expected_provider=None):
    """Verify a self-contained chain. No payment API, delivery or identity inference."""
    _bytes(trusted_issuer, 32)
    meta, signer, data = _parse(record)
    kind, provider = meta["type"], meta["provider"]
    if expected_provider is not None and provider != expected_provider:
        raise ValueError("Wrong provider")
    if kind == RECEIPT:
        _fields(data, "purchase buyer paid_at")
        _bytes(data["purchase"], 32)
        _bytes(data["buyer"], 32)
        if signer != trusted_issuer or len({signer, provider, data["buyer"]}) != 3:
            raise ValueError("Untrusted issuer or overlapping keys")
        if type(data["paid_at"]) is not int or not 0 < data["paid_at"] <= int(time.time()):
            raise ValueError("Invalid payment time")
        return {**meta, **data, "issuer": signer}
    _fields(data, "parent report")
    parent = data["parent"]
    required = DISPUTE if kind == RESOLUTION else RECEIPT
    # Check before descent to cap nested verification at three signatures.
    if _parse(parent)[0]["type"] != required:
        raise ValueError("Wrong parent record")
    event = verify_event(parent, trusted_issuer, provider)
    if signer != event["buyer"] or meta["resource"] != event["resource"]:
        raise ValueError("Wrong buyer or resource")
    report = data["report"]
    if kind == REVIEW:
        _validate_review(report)
        event["review"] = report
    elif kind == DISPUTE:
        if report not in REASONS:
            raise ValueError("Invalid dispute reason")
        event["dispute"] = report
    else:
        if report not in OUTCOMES:
            raise ValueError("Invalid resolution")
        event["resolution"] = report
    event["type"] = kind
    return event


def _report(kind, parent, buyer_key, issuer, report):
    info = verify_event(parent, issuer)
    meta = _meta(kind, info["resource"], info["provider"])
    result = ldp.sign(ldp.pack({"parent": parent, "report": report}), meta, buyer_key)
    verify_event(result, issuer)
    return result


def review(receipt, buyer_key, issuer, *, delivery, decryption="untested", rating=None, comment=None):
    data = dict(delivery=delivery, decryption=decryption)
    if rating is not None:
        data["rating"] = rating
    if comment is not None:
        data["comment"] = comment
    return _report(REVIEW, receipt, buyer_key, issuer, data)


def dispute(receipt, buyer_key, issuer, reason):
    return _report(DISPUTE, receipt, buyer_key, issuer, reason)


def resolve(dispute_record, buyer_key, issuer, outcome):
    return _report(RESOLUTION, dispute_record, buyer_key, issuer, outcome)


def summarize(records, provider, trusted_issuer):
    """Merge raw envelopes across pages before counting. Conflicts never earn an extra vote."""
    _bytes(provider, 32)
    _bytes(trusted_issuer, 32)
    if provider == trusted_issuer:
        raise ValueError("Select an independent issuer")
    groups = defaultdict(list)
    rejected = 0
    for record in records:
        try:
            event = verify_event(record, trusted_issuer, provider)
        except (ValueError, KeyError, TypeError, RecursionError, UnsupportedAlgorithm):
            rejected += 1
            continue
        groups[event["purchase"]].append(event)
    history = []
    conflicts = []
    for purchase, events in sorted(groups.items()):
        row = {}
        conflict = False
        for event in events:
            for field, value in event.items():
                if field == "type":
                    continue
                if field in row and row[field] != value:
                    conflict = True
                row[field] = value
        if conflict:
            conflicts.append(purchase)
        else:
            history.append(row)
    reviews = [row["review"] for row in history if "review" in row]
    return {"provider": provider, "trusted_issuer": trusted_issuer,
            "observed_purchases": len(history), "reviews": len(reviews),
            "buyer_reported_missing": sum(r["delivery"] == "missing" for r in reviews),
            "buyer_reported_decrypted": sum(r["decryption"] == "success" for r in reviews),
            "buyer_reported_failed": sum(r["decryption"] == "failed" for r in reviews),
            "open_disputes": sum("dispute" in r and "resolution" not in r for r in history),
            "resolved_disputes": sum("resolution" in r for r in history),
            "conflicting_purchases": conflicts, "rejected": rejected, "history": history}


def get_provider_reputation(provider, trusted_issuer, after=None):
    """One bounded page of gateway observations. Recompute from raw data across pages."""
    _bytes(provider, 32)
    _bytes(trusted_issuer, 32)
    page = ldp.search(provider=provider, history="1", after=after)["transactions"]
    edges = page["edges"]
    if len(edges) > 25:
        raise ValueError("Oversized history page")
    records, unavailable, fetched = [], [], []
    for edge in edges:
        tx = edge["node"]["id"]
        try:
            records.append(ldp.fetch(tx))
            fetched.append(tx)
        except (ValueError, requests.RequestException, RecursionError):
            unavailable.append(tx)
    more = page["pageInfo"]["hasNextPage"]
    return {**summarize(records, provider, trusted_issuer), "scope": "single_page",
            "next_cursor": edges[-1]["cursor"] if edges and more else None,
            "fetched": fetched, "unavailable": unavailable}

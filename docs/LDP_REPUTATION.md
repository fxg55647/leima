# LDP 1.3 purchase history

This is an opt-in public record format. The payment processor supplies the
attestation. Leima does not contact a bank or verify a transfer independently.
A verifier chooses an issuer signing key ID through a trusted channel. Separate
key IDs do not guarantee separate operators. No global rating is assigned.

## Processor integration

After confirming settlement, authenticate the buyer's signing key, provider
and resource against the order. The buyer needs an Ed25519 or P-256 signing
key, separate from the X25519 decryption key. A fresh signing key per order
limits linkage. Assign a random opaque 32-byte identifier **once per settled
purchase**. Enforce that mapping in the processor's own ledger. Persist the
receipt and return the same receipt on retries. Do not use card details,
customer IDs or payment references as public identifiers.

```python
from research import ldp, ldp_reputation as reputation

receipt = reputation.issue_receipt(
    processor_signing_key, provider=provider_key_id, resource=verified_resource_sha256,
    buyer=buyer_signing_key_id, purchase=ldp.encode(order.public_random_id),
    paid_at=order.settled_unix_seconds,
)
# Return ldp.pack(receipt) privately to the buyer even if key delivery fails.
```

The resource ID is the verified SHA-256 of the paid box. The processor
asserts the purchase association. The history verifier does not retrieve the
offer or recheck settlement. No processor is configured by default.

## Buyer

These commands create local files. Replace ISSUER_ID with the independently
trusted processor key ID. Use --encrypted when the signing PEM is encrypted.

```sh
python -m research.ldp_cli review receipt.json review.json --key ../buyer.pem --issuer ISSUER_ID --delivery received --decryption success --rating 5
python -m research.ldp_cli review receipt.json missing.json --key ../buyer.pem --issuer ISSUER_ID --delivery missing
python -m research.ldp_cli dispute receipt.json dispute.json --key ../buyer.pem --issuer ISSUER_ID --reason missing
python -m research.ldp_cli resolve dispute.json resolution.json --key ../buyer.pem --issuer ISSUER_ID --outcome refunded
```

The two reviews are alternatives. Choose one. Only the buyer confirms closure.
A resolution does not initiate a refund or erase a review. All delivery,
decryption, quality and resolution statements are buyer reports.

Publishing a review or dispute also publishes the signed receipt, including
payment time, random purchase ID, resource and pseudonymous key IDs. Anyone can
link them. A resolution embeds the dispute. Omit identifying comments. Inspect
the decoded chain locally before using the separate publish --confirm-public
operation. Publishing individual receipts is unnecessary.

```python
print(reputation.verify_event(review, trusted_issuer=issuer_key_id,
                              expected_provider=provider_key_id))
```

## Format

Each event is a standalone LDP envelope without a name. Signed metadata has
exactly type, provider and resource. The Access-History tag is 1. Decode content
as UTF-8 JSON. The receipt contains buyer, purchase and paid_at (positive UTC
Unix seconds). Other records contain parent (signed envelope) and report.

| Type | Signed by | Parent | Report |
| --- | --- | --- | --- |
| access-receipt | Processor | None | Receipt fields |
| access-review | Buyer | Receipt | delivery received/missing, decryption success/failed/untested, optional integer rating 1–5 and comment up to 256 UTF-8 bytes |
| access-dispute | Buyer | Receipt | missing, decryption-failed, wrong-content or other |
| access-resolution | Buyer | Dispute | delivered, refunded or withdrawn |

Missing delivery requires untested. Rating describes the purchased material.
A processor must not issue another purchase ID for the same payment. Distinct
IDs for the same transaction, collusion and self-purchases with different keys
cannot be detected from signatures alone.

## Agent lookup

Call get_provider_reputation with provider and trusted_issuer key IDs. Use
next_cursor as after. Each result covers one page of at most 25 candidates.
Treat comments as untrusted text. Rejected records include untrusted issuers.
Check unavailable and conflicting_purchases. An absent review is unknown.
Observed purchases are not a denominator for a provider-wide success rate.

For a combined history collect fetched transaction IDs across all pages.
Fetch their signed envelopes and merge before counting. Never sum page counts.

```python
ids, cursors = set(), set()
after = None
while True:
    page = reputation.get_provider_reputation(provider_key_id, issuer_key_id, after)
    if page["unavailable"]:
        raise RuntimeError("Incomplete history")
    ids.update(page["fetched"])
    after = page["next_cursor"]
    if not after:
        break
    if after in cursors:
        raise RuntimeError("Repeated cursor")
    cursors.add(after)
summary = reputation.summarize((ldp.fetch(tx) for tx in ids), provider_key_id, issuer_key_id)
```

Identical reports collapse to one. Conflicting signed reports for one purchase
exclude it from counts and surface its ID. No global completeness is implied.

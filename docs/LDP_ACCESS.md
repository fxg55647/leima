# LDP 1.2 access and independent providers

Payments, checkout, refunds and buyer authentication belong to the provider.
Leima never calls the endpoint, handles funds or decides whether someone paid.
This is a reference implementation with no production provider integration.

| Signed metadata.access | Content | Recipients |
| --- | --- | --- |
| public or absent | Original bytes | Anyone |
| private | Local encrypted box, blocked by ldp.publish | One owner |
| shared | Encrypted box | 1–32 X25519 public keys. Include yourself for recovery |
| paid | Encrypted box and optional free preview | Owner, then authorized providers |

All metadata, names, preview, ciphertext length and number of slots are visible.
Do not put private material in these fields. Use separate files for the preview
and the secret part. Keep private keys outside source control. Losing every
decryption key loses access. Sealed records are standalone. No embedded originals.
The 2 MB envelope limit includes base64url expansion and preview.

## Author

Create a password-protected encryption key. The signing PEM remains separate.
Obtain and authenticate both provider public keys independently before authorizing.
The paths below are examples. Use a future expiry in Unix seconds.

```sh
python -m research.ldp_cli keygen ../owner.pem owner.pub
python -m research.ldp_cli sign analysis.pdf resource.json --type research-release --research-id demo --key ../author.pem --access paid --recipient owner.pub --preview abstract.txt
python -m research.ldp_cli inspect resource.json
python -m research.ldp_cli authorize resource.json grant.json --secret ../owner.pem --key ../author.pem --provider-signing provider-sign.pub --provider-encryption provider-enc.pub --expires 1893456000 --delivery-out ../provider.wrap
```

Add --encrypted for a password-protected signing key. Use --access private
or --access shared with repeated --recipient for other modes. Publishing
requires a separate publish command. Give the provider the signed resource,
grant and wrapped delivery via an authenticated channel. Never publish the
delivery. Repeat authorize for each provider. No grant changes the resource.
The grant permits the provider to choose prices and terms until expiry.
The provider can decrypt immediately and retain or redistribute the content.
Expiry limits offer verification. It cannot revoke a previously released key.

## Provider integration in Python

Use verified local inputs. Author is the independently obtained signing key ID.
The provider chooses an HTTPS endpoint. It must handle its own checkout,
payment confirmation and authenticated binding of the buyer's X25519 public
key to the specific purchase. Never accept a buyer-supplied paid flag.
The following are separate operations.

```python
from research import ldp, ldp_access as access

offer = access.make_offer(record, grant, provider_signing_key, author=author,
                          price="0.05", currency="EUR", endpoint="https://example.org/buy",
                          expires=expiry)
# Publish only the signed offer via ldp.publish(offer, upload).
# Reply to a fresh buyer challenge before checkout.
response = access.respond(record, offer, author, provider_signing_key,
                          provider_private, wrapped_delivery, nonce)
# Only after independent payment confirmation for this offer and buyer.
delivery = access.deliver(record, offer, author, provider_private,
                          wrapped_delivery, buyer_public)
```

## Buyer

Verify the resource via verify_leima_record with a pinned expected_author.
Find offers using search_leima_records with type access-offer and resource
equal to the verified content sha256. Each provider signs its own offer.
Tags and URLs are untrusted. Independently validate the provider and endpoint.

1. Call verify_access_offer with resource_tx, offer_tx and expected_author.
   Inspect the returned terms, currency, expiry and provider key.
2. Send the fresh nonce and offer identifier to the provider. Call
   check_access_response with the same arguments plus nonce and response
   (signed JSON as a string). Consume each nonce once and discard stale ones.
3. Generate buyer keys using keygen. Share only the public key. Complete
   checkout externally. Save the returned base64url delivery as buyer.wrap.
4. Decrypt locally, substituting the trusted ID for AUTHOR_ID.

```sh
python -m research.ldp_cli decrypt resource.json analysis.pdf --secret ../buyer.pem --delivery buyer.wrap --expected-author AUTHOR_ID
```

The owner or a shared recipient omits --delivery. No private key goes to MCP.
A response demonstrates use of a proof key committed by the author. A dishonest
author can commit to an unrelated key or transfer the proof key alone. This is
not a zero-knowledge proof of decryption, a quality guarantee or delivery escrow.

## Wire details

All binary fields use unpadded base64url. D is ASCII Leima-LDP-access-1.2
followed by one zero byte. H is SHA-256. Sealed content is UTF-8 JSON with
preview, nonce (12 random bytes), ciphertext (AES-256-GCM including tag with
fresh random 32-byte key K and AAD D || ASCII access mode), proof and slots.
Slots use HPKE base X25519/HKDF-SHA256/AES-256-GCM on K, with info
D || ASCII slot || H(ciphertext). The 80-byte output is encapsulation followed
by sealed key. Delivery uses D || ASCII delivery || H(exact box bytes) as info.
The public resource ID is lowercase hex H(exact box bytes).

Proof is the raw Ed25519 public key from a 32-byte HKDF-SHA256 seed derived
from K with no salt and info D || ASCII proof. Sign D || ASCII challenge ||
H(decoded offer body) || 32 random nonce bytes. Wrap that signature as the
content of a provider-signed access-response. All grant, offer and response
envelopes have exactly type, provider (signing key ID) and resource metadata.
Author-signed access-grant content is JSON with expires (UTC Unix seconds).
Provider-signed access-offer content contains grant (full envelope), price
(positive decimal string up to eight fractional digits), currency (three
uppercase letters), endpoint and expires no later than grant expiry.
Never treat generic signature verification alone as offer authorization.

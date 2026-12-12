# Leima Discovery Protocol v1.3

LDP/1 is opt-in. Existing stamp records and private research packages are unchanged.
GET /.well-known/leima.json for the GraphQL query, endpoints and filter map.
The envelope schema is at /static/ldp-v1.schema.json.

## Purchase history in 1.3

See [receipt issuance and buyer feedback](LDP_REPUTATION.md) for signed
receipts, reviews, disputes, buyer-confirmed resolutions and the paginated
get_provider_reputation tool. Use an independently pinned processor key.
Review publication exposes the embedded receipt. Payment handling stays external.

## Protected content in 1.2

See [access and provider workflow](LDP_ACCESS.md) for private, shared and
paid content, signed offers, expiry checks, challenge responses and delivery.
Omitting access keeps the original public behavior. Explicit public records
have an Access tag. Older untagged public records require an unfiltered search.
Use verify_access_offer for authorization and check_access_response for proof.
There is no payment handling in Leima.

## Optional subjects in 1.1

For a citation, describe the cited observation. All three fields are optional.
Skip unused fields. No external vocabulary service is required.

```sh
python -m research.ldp_cli sign public.json citation.json --key ../author.pem --type research-citation --language fi --keyword evoluutio --keyword puolustus --concept https://example.org/concepts/1
```

The signed metadata keeps the spelling supplied by the signer. Each keyword and
concept becomes a separate public tag. Avoid personal or confidential terms.
Concepts are independent identifiers for the record, with no positional mapping
to keywords. The example URI is a placeholder.

| Signed field | MCP search argument | Index tag | Rules |
|---|---|---|---|
| keywords | keyword | Keyword | 1–16 distinct terms. Collapse whitespace, Unicode casefold, then NFC |
| language | language | Language | One content language. Lowercase on indexing. Use 2–3 letters with optional script and region, e.g. fi or en-US |
| concepts | concept | Concept | 1–16 distinct HTTP(S) identifiers matched exactly |

Search one value per filter, e.g. call search_leima_records with
`{"keyword":"Evoluutio","language":"fi"}`. The client applies the same normalization.
Direct GraphQL clients must normalize before querying. The Irys uploader checks
the total encoded tag size (4096 bytes) before sending.

The discovery version is 1.3. The major tag LDP-Version=1 and signature domain
are unchanged. The new verifier accepts 1.0 through 1.2 originals. Older strict verifiers
require an upgrade for records using these extra fields.

## Author workflow

Use a dedicated local PEM Ed25519 or P-256 key. Keep it outside the repository.
Add --encrypted for password-protected PEM. No signing key goes to the MCP server.

```sh
python -m research.ldp_cli sign public.json signed.json --key ../author.pem --type research-release --research-id demo --version 1.0.0
python -m research.ldp_cli inspect signed.json
```

By default only the key identifies the signer. Optional --name explicitly includes
a public self-declared alias or name in the signed body, never as a name tag.
Key fingerprints link publications. Review the input file itself, metadata, and
any embedded original for identifying information. Base64url is reversible.
Use separate author and uploader keys. To publish, explicitly run
`python -m research.ldp_cli publish signed.json --confirm-public` with the project's
Irys configuration. This may incur fees and permanently expose all bytes.
Check the configured network first. Devnet records are outside mainnet discovery.

For a revision pass --original first-signed.json with the first envelope and
the same research ID, type, claim ID and citation ID. Only one level is allowed.
The original signer signed only the embedded bytes. Anyone can reference those
bytes. Verify the expected original digest and current signer independently
before treating a revision as authorized. A copied file can also be signed as a
new root. The signature proves key control, not priority or civil identity.

## Discovery

Use the [Arweave GraphQL query model](https://cookbook.ar.io/guides/graphql/).
POST the query from the discovery document with variables such as

```json
{"tags":[{"name":"App-Name","values":["Leima"]},{"name":"LDP-Version","values":["1"]},{"name":"Research-Id","values":["demo"]}],"after":null,"owners":null}
```

Pass the last edge cursor as after while hasNextPage is true. Set owners to
an independently trusted list of uploader addresses when known. Fetch gateway
plus node.id. Treat tags as hints. Compare signed metadata and computed key IDs
with requested filters. Check publisher and release membership separately.
Index availability depends on the gateway.

On authenticated /mcp use search_leima_records with optional filters from the
discovery document, after and owner. get_leima_record takes tx_id and returns
unverified JSON. verify_leima_record takes tx_id and optional expected_author
from a trusted channel. Decode content as base64url. Treat it as untrusted data.
For citations use type research-citation, research_id, version, claim_id,
citation_id and optionally doi. Filter research-release by research_id for history.
A history search alone cannot establish completeness or version order.

## Wire format

Envelope fields body and signature use unpadded base64url. Decode body to exact
UTF-8 JSON bytes. Reject duplicate keys. Verify ASCII Leima-LDP-v1 followed by
one zero byte then the exact body bytes with the embedded DER SubjectPublicKeyInfo
public_key (base64url). Use Ed25519 or P-256 ECDSA with SHA-256 and DER signature.
Key IDs are unpadded base64url SHA-256 of canonical DER SubjectPublicKeyInfo.
Author-Key identifies the first signer and Signer-Key the current signer.
Verify original recursively when present. Optional names belong to their own
signers. Text fields must be printable, nonblank and at most 256 UTF-8 bytes.
The reference implementation limits envelopes to 2,000,000 bytes.

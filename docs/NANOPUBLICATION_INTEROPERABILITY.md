# Leima nanopublication interoperability

## Reproduce the first round trip

On 2026-12-11 the adapter exported L1 from the public research example at staging commit
`46a32ceee538f1c6782d018e503a15da75c01aba`. L1 assesses the phrase “virallisia kieliä”.
C1 uses “kansalliskieliksi”. Joining them by source ID would silently change the reviewed claim.

The signed [TriG](../research/example/L1.trig) is the publication receipt. The Knowledge Pixels
test registry accepted it twice with the same identifier. A separate read through the MCP
tool implementation returned the same signed graph. Both retrieval paths verified the signature
and trusty URI. The CLI also compared the provenance link and SHA-256 against bytes downloaded
from the pinned GitHub URL. The referenced legacy Irys devnet stamp has unconfirmed availability.
The verified bytes are the research JSON containing L1. The underlying original input and verdict
ZIP were unavailable in that example. The historical semantic review was reused.

[Read the published test record](https://test.registry.knowledgepixels.com/np/RAnbKOzchdbXLhfwIqeEzWwARZOj5KsUn358fYY0Mmo2w.trig)

Use a separate virtual environment for the integration. From the repository root:

```sh
python -m pip install -r research/requirements-nanopub.txt
python -m research.nanopublication research/example/research.json draft.trig
python -m research.nanopublication research/example/research.json signed.trig --agent-id urn:example:demo-signer
python -m research.nanopublication research/example/research.json research/example/L1.trig --mode test --approve-uri https://w3id.org/np/RAnbKOzchdbXLhfwIqeEzWwARZOj5KsUn358fYY0Mmo2w
```

Draft output must be a new file. The second command with an agent ID creates a one-use
in-memory key unless a key file is supplied. Inspect the signed TriG, including all free text,
before approving its URI. For another record, supply its public immutable HTTPS URL using
`--package` and select the stamp using `--stamp`. A qualifying source has explicit public access.
The adapter can also project a released `LeimaCitationVerdict` 0.1 JSON containing
`source.access=public`. Supply the exact release-copy URL and bytes for that workflow.
The projection preserves agent-supplied versus independently acquired provenance.

## What the assertion means

The proposal for **Independent Evidence Attestation** binds an assessment to a claim,
source and versioned evidence. The assertion graph records the assessment category and its
target. When available, a separate observation carries acquisition method, source and
rights-cleared excerpt. PROV records derivation. Publication information identifies the
publisher. The signature identifies the signer. Original review model and time are carried
when available. L1 does not identify its reviewer or model.

| Proposed Leima predicate | Meaning |
| --- | --- |
| reviewedClaim | Exact wording assessed by the service |
| inputHash, verdictHash | Original Leima input and verdict commitments, respectively |
| packageSha256 | Hash of exact bytes at the release URI |
| sourceLocator | Locator supplied with the research source |
| acquisitionMethod, reviewModel | Acquisition provenance and model label from the citation verdict |

Dublin Core, RDF and PROV carry identifiers, versions, values, rights and derivations.
An input commitment can cover several inputs. It cannot serve as a PDF checksum.
Excerpts default to zero characters. Opt in with `--quote-limit N --quote-rights HTTPS_URI`
after establishing publication rights. The release reviewer must check claims and verdict
summaries for sensitive material as well. FORRT drafts have their own live field constraints.

## Identity, history and release

For repeated signing, supply `--agent-id URI --key PATH` using an RSA private key readable
only by the release operator, outside the checkout. Add `--key-declaration intro.trig` to
create a separately signed public key declaration using nanopub-py's NanopubIntroduction.
A service URI can identify an agent. The test signer used a disposable UUID and key. For
rotation generate a fresh protected key, review a new declaration and retain both public
declarations for verifying historical signatures. Operator identity binding and deployment
of a production declaration still require the release owner.

Production CLI submission requires a separately controlled JSON file via `--production-policy`.
Its `approved_records` object maps the exact signed URI to an object containing `approved_by`
and `package_sha256`. Keep that file writable only by human release approvers. By default
the CLI also requires `--approve-uri`. Setting `automatically_submit_approved_records` to
true allows submission of those exact preapproved records. The network destination is fixed
per mode and redirects are disabled. Reuse the saved TriG on retry.

A changed claim, source or dependency requires a new review. The byte comparison rejects
reuse against a changed research release. For a replacement, record `npx:supersedes` in
publication information. For an erroneous record issue a signed `npx:retracts` assertion.
Retain the old URI and associated package. A dependency change pending review belongs in
the research workflow. Automated dependency tracking and publication of corrections are
outside the demonstrated round trip.

## FORRT and Science Live

The optional probe uses the actual FORRT Research MCP tool implementations. Install the
server at commit `62f057331e83240d21295ad815879876410db119` in the separate environment.
Run `python -m research.forrt_probe URI report.json`. The [measured response](../research/example/L1-forrt.json)
includes UTC time, version, template identifiers, field constraints and vocabulary source.
Quote fields came from the live template with no reported drift. The CiTO lookup returned
a live value list. The lookup delegates fallback and drift comparison to FORRT.
The Science Live constellation lookup returned HTTP 404 for this test URI. Recognition of
this type by the production index remains unverified.

| Target | Mapping condition |
| --- | --- |
| Quote with comment | Verbatim rights-cleared passage, source and required live fields. Use FORRT verify_quote for PDFs. |
| AIDA / FORRT Claim | Independently author and validate the statement and required classification. L1 alone supplies neither. |
| PICO / PCC | Requires a research question with the corresponding components. |
| Study, reproduction, replication, outcome | Requires a documented study and its outcome. A citation assessment alone is insufficient. |
| CiTO | A separately justified relation from the live vocabulary can link to prior work. |
| Synthesis | Requires a synthesis of identified works and outcomes. |
| Independent Evidence Attestation | Separate signed record linking the exact assessed claim and evidence. |

For a candidate paper, use OpenAIRE and FORRT DOI resolution, Replication Radar for prior
evaluations and FORRT for PDF quote verification. The legal-text demo has no DOI or PDF.
These services remain optional. The next interoperability experiment is a DOI-backed, openly
licensed PDF with an existing FORRT claim URI, verified passage and independently retrievable
evidence ZIP. Agree a template and discovery/indexing rules with Science Live and Knowledge
Pixels before claiming native support for this type.

## MCP and tests

With the optional MCP SDK installed, launch `python -m research.nanopublication_mcp` over
stdio. The two tools prepare a draft or retrieve a verified external graph by artifact code.
Imported TriG retains its complete provenance and original URI. The retrieval result marks
the record as external and the semantic review by the importer as false. The CLI owns writes.

Tested with nanopub 2.3.0, RDFLib 7.6.0 and FORRT Research MCP 0.2.0. The official fixtures
in tests/fixtures/nanopublications come from nanopub-testsuite commit
`846aac851d755cd127c5b540735d1768103cefef` under the supplied license. The tests use the
same is_valid, has_valid_signature and has_valid_trusty properties as upstream. Run
`python -m pytest tests/test_nanopublication.py tests/test_mcp.py tests/test_research_package.py tests/test_research_evidence_store.py`.

[Upstream validation tests](https://github.com/Nanopublication/nanopub-py/blob/main/tests/test_testsuite.py) ·
[Nanopublication guidelines](https://nanopub.net/docs/guidelines/) ·
[FORRT Research MCP](https://github.com/ScienceLiveHub/forrt-research-mcp) ·
[Replication Radar](https://github.com/ScienceLiveHub/replication-radar)
On 2026-12-11 the four selected test modules completed with 82 passed and 79 warnings in 19.94 seconds. The full repository suite was not run.

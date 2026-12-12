"""Export a Leima research stamp and verify the link to the exact research file."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

import requests
from nanopub import Nanopub, NanopubConf, NanopubIntroduction
from nanopub.definitions import TEST_NANOPUB_REGISTRY_URL, NANOPUB_REGISTRY_URLS
from nanopub.profile import Profile
from rdflib import Dataset, Literal, Namespace, URIRef
from rdflib.namespace import DCTERMS, PROV, RDF

L = Namespace("https://leima.fi/ns/evidence#")
SERVICE = URIRef("https://leima.fi/")
DEMO = ("https://raw.githubusercontent.com/fxg55647/leima/"
        "46a32ceee538f1c6782d018e503a15da75c01aba/research/example/research.json")


def https_uri(value):
    url = urlsplit(value)
    if url.scheme != "https" or not url.hostname or url.username or url.password or url.query:
        raise ValueError("Expected public HTTPS identifier without credentials or query")
    return URIRef(value)


def export(raw, stamp_id, package_uri, profile=None, test=False, *, quote_limit=0, quote_rights=None):
    data = json.loads(raw)
    if data.get("type") == "LeimaCitationVerdict":
        return export_verdict(data, raw, package_uri, profile, test, quote_limit, quote_rights)
    stamp, = [s for s in data["stamps"] if s["id"] == stamp_id]
    source, = [s for s in data["sources"] if s["id"] == stamp["source"]]
    if source.get("access") != "public":
        raise ValueError("Source must be explicitly public")
    if not re.fullmatch("[0-9a-f]{64}", stamp["input_hash"]):
        raise ValueError("Invalid input hash")
    package = https_uri(package_uri)
    np = Nanopub(conf=NanopubConf(profile=profile, use_test_server=test,
                 derived_from=str(package), publication_attributed_to=str(SERVICE),
                 add_pubinfo_generated_time=False))
    ns = np.namespace
    np.pubinfo.add((ns[""], DCTERMS.publisher, SERVICE))
    assessment, claim = ns["assessment"], ns["claim"]
    source_uri = https_uri(source["url"])
    for triple in [
        (assessment, RDF.type, L.IndependentEvidenceAttestation),
        (assessment, L.reviewedClaim, claim),
        (claim, RDF.value, Literal(stamp["claim_text"])),
        (assessment, DCTERMS.source, source_uri),
        (assessment, RDF.value, Literal(stamp["assessment"])),
        (assessment, L.inputHash, Literal(stamp["input_hash"])),
        (assessment, DCTERMS.identifier, Literal(stamp_id)),
        (assessment, PROV.wasAttributedTo, SERVICE),
        (assessment, PROV.wasDerivedFrom, https_uri(stamp["url"])),
        (package, DCTERMS.identifier, Literal(data["id"])),
        (package, DCTERMS.hasVersion, Literal(data["version"])),
        (package, L.packageSha256, Literal(hashlib.sha256(raw).hexdigest())),
        (source_uri, DCTERMS.identifier, Literal(source["id"])),
    ]:
        np.assertion.add(triple)
    if quote_limit < 0:
        raise ValueError("Negative excerpt limit")
    if quote_limit:
        quote = source.get("quote", "")
        if not quote_rights or not quote or len(quote) > quote_limit:
            raise ValueError("Excerpt requires a rights URI and must fit the configured limit")
        observation = ns["excerpt"]
        np.assertion.add((assessment, PROV.used, observation))
        np.assertion.add((observation, RDF.value, Literal(quote)))
        np.assertion.add((observation, DCTERMS.rights, https_uri(quote_rights)))
        np.assertion.add((observation, PROV.wasDerivedFrom, source_uri))
    if source.get("locator"):
        np.assertion.add((assessment, L.sourceLocator, Literal(source["locator"])))
    if not np.is_valid:
        raise ValueError("Invalid nanopublication structure")
    return np


def export_verdict(record, raw, package_uri, profile, test, quote_limit, quote_rights):
    """Project the public fields of the stamp_citation response."""
    source, verdict, evidence = record["source"], record["verdict"], record["evidence"]
    if source.get("access") != "public":
        raise ValueError("Mark source.access public in a reviewed release copy before export")
    if record.get("schema_version") != "0.1" or verdict.get("nature") != "ai_assessment":
        raise ValueError("Unsupported citation verdict")
    package = https_uri(package_uri)
    np = Nanopub(conf=NanopubConf(profile=profile, use_test_server=test,
                 derived_from=str(package), add_pubinfo_generated_time=False))
    ns = np.namespace
    assessment, claim, observation = ns["assessment"], ns["claim"], ns["observation"]
    graph = np.assertion
    graph.add((assessment, RDF.type, L.IndependentEvidenceAttestation))
    graph.add((assessment, L.reviewedClaim, claim))
    graph.add((claim, RDF.value, Literal(record["claim"])))
    graph.add((assessment, RDF.value, Literal(verdict["category"])))
    graph.add((assessment, DCTERMS.description, Literal(verdict["summary"])))
    graph.add((assessment, PROV.used, observation))
    graph.add((assessment, PROV.wasAttributedTo, SERVICE))
    graph.add((observation, L.acquisitionMethod, Literal(source["provenance"])))
    if source.get("final_url") or source.get("url"):
        graph.add((observation, DCTERMS.source, https_uri(source.get("final_url") or source["url"])))
    for field, predicate in (("input_hash", L.inputHash), ("verdict_hash", L.verdictHash)):
        if not re.fullmatch("[0-9a-f]{64}", evidence[field]):
            raise ValueError(f"Invalid {field}")
        graph.add((assessment, predicate, Literal(evidence[field])))
    graph.add((package, L.packageSha256, Literal(hashlib.sha256(raw).hexdigest())))
    for field in ("arweave_url", "package_url"):
        if evidence.get(field):
            graph.add((assessment, PROV.wasDerivedFrom, https_uri(evidence[field])))
    if verdict.get("timestamp"):
        graph.add((assessment, PROV.generatedAtTime, Literal(verdict["timestamp"])))
    if verdict.get("model"):
        graph.add((assessment, L.reviewModel, Literal(verdict["model"])))
    if quote_limit:
        quote = source.get("cited_passage")
        if not quote or not quote_rights or len(quote) > quote_limit:
            raise ValueError("Excerpt requires a rights URI and must fit the configured limit")
        graph.add((observation, RDF.value, Literal(quote)))
        graph.add((observation, DCTERMS.rights, https_uri(quote_rights)))
    np.pubinfo.add((ns[""], DCTERMS.publisher, SERVICE))
    if not np.is_valid:
        raise ValueError("Invalid nanopublication structure")
    return np

def verify(np, package, raw):
    if not (np.is_valid and np.has_valid_trusty and np.has_valid_signature):
        raise ValueError("Invalid signed nanopublication")
    if (https_uri(package), L.packageSha256, Literal(hashlib.sha256(raw).hexdigest())) not in np.assertion:
        raise ValueError("Research package digest mismatch")
    if (np.assertion.identifier, PROV.wasDerivedFrom, https_uri(package)) not in np.provenance:
        raise ValueError("Research package provenance mismatch")


def publish(np, mode, approved_uri):
    if mode not in ("test", "production") or approved_uri != np.source_uri:
        raise ValueError("Approve the exact signed URI and choose a network")
    registry = TEST_NANOPUB_REGISTRY_URL if mode == "test" else NANOPUB_REGISTRY_URLS[0]
    response = requests.post(registry, data=np.serialize().encode(),
                             headers={"Content-Type": "application/trig"},
                             allow_redirects=False, timeout=30)
    if not (200 <= response.status_code < 300 or response.status_code == 409):
        raise RuntimeError(f"Registry returned HTTP {response.status_code}")
    artifact = np.source_uri.rsplit("/", 1)[-1]
    result = requests.get(registry + artifact + ".trig", allow_redirects=False, timeout=30)
    if result.status_code != 200:
        raise RuntimeError(f"Registry read returned HTTP {result.status_code}")
    fetched = Nanopub(rdf=Dataset().parse(data=result.content, format="trig"))
    if fetched.source_uri != np.source_uri:
        raise ValueError("Fetched URI differs from submitted URI")
    return fetched


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("research", type=Path)
    parser.add_argument("trig", type=Path)
    parser.add_argument("--stamp", default="L1")
    parser.add_argument("--package", default=DEMO)
    parser.add_argument("--mode", choices=["dry-run", "test", "production"], default="dry-run")
    parser.add_argument("--agent-id")
    parser.add_argument("--key", type=Path)
    parser.add_argument("--approve-uri")
    parser.add_argument("--production-policy", type=Path)
    parser.add_argument("--key-declaration", type=Path)
    parser.add_argument("--quote-limit", type=int, default=0)
    parser.add_argument("--quote-rights")
    args = parser.parse_args()
    raw = args.research.read_bytes()
    if args.mode == "dry-run":
        profile = None
        if args.agent_id:
            profile = Profile(agent_id=args.agent_id, name=args.agent_id, private_key=args.key)
        if args.key_declaration:
            if not args.key or not profile:
                parser.error("Key declaration requires a persistent key and agent ID")
            intro = NanopubIntroduction(NanopubConf(profile=profile))
            intro.sign()
            with args.key_declaration.open("x", encoding="utf-8") as file:
                file.write(intro.serialize())
        np = export(raw, args.stamp, args.package, profile,
                    quote_limit=args.quote_limit, quote_rights=args.quote_rights)
        if profile:
            np.sign()
            verify(np, args.package, raw)
        with args.trig.open("x", encoding="utf-8") as file:
            file.write(np.serialize())
    else:
        np = Nanopub(rdf=args.trig)
        verify(np, args.package, raw)
        # Rebuild the public projection at the release boundary. Reject extra
        # assertion text, private sources, or excerpts without renewed clearance.
        expected = export(raw, args.stamp, args.package, quote_limit=args.quote_limit,
                          quote_rights=args.quote_rights)
        def local_term(term):
            if isinstance(term, URIRef) and str(term).startswith(str(expected.namespace)):
                return URIRef(str(np.namespace) + str(term)[len(str(expected.namespace)):])
            return term
        expected_assertion = {tuple(local_term(t) for t in triple) for triple in expected.assertion}
        if set(np.assertion) != expected_assertion:
            parser.error("Signed assertion differs from the approved public projection")
        approved = args.approve_uri
        if args.mode == "production":
            if not args.production_policy:
                parser.error("Production requires an operator-controlled approval policy")
            policy = json.loads(args.production_policy.read_text(encoding="utf-8"))
            decision = policy["approved_records"].get(np.source_uri, {})
            if not decision.get("approved_by") or decision.get("package_sha256") != hashlib.sha256(raw).hexdigest():
                parser.error("Missing human approval for this record and package")
            if policy.get("automatically_submit_approved_records") is True:
                approved = np.source_uri
        fetched = publish(np, args.mode, approved)
        verify(fetched, args.package, raw)
    print(np.source_uri or "Valid unsigned draft")


if __name__ == "__main__":
    main()





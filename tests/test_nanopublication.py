import json
from pathlib import Path

import pytest

pytest.importorskip("nanopub")
from nanopub import Nanopub
from rdflib import Literal
from rdflib.namespace import RDF
from research.nanopublication import DEMO, L, export, publish, verify

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "research/example"
CASES = ROOT / "tests/fixtures/nanopublications"


def test_public_example(monkeypatch):
    def offline(*args, **kwargs):
        pytest.fail("Dry-run made a network request")
    monkeypatch.setattr("requests.sessions.Session.request", offline)
    raw = (EXAMPLE / "research.json").read_bytes()
    record = json.loads(raw)
    draft = export(raw, "L1", DEMO)
    claim, = draft.assertion.objects(None, L.reviewedClaim)
    assert draft.assertion.value(claim, RDF.value) == Literal(record["stamps"][0]["claim_text"])
    assert record["sources"][0]["quote"] not in draft.serialize()
    signed = Nanopub(rdf=EXAMPLE / "L1.trig")
    verify(signed, DEMO, raw)
    with pytest.raises(ValueError, match="digest"):
        verify(signed, DEMO, raw + b" ")
    with pytest.raises(ValueError, match="Approve"):
        publish(signed, "production", None)
    record["sources"][0]["access"] = "private"
    with pytest.raises(ValueError, match="public"):
        export(json.dumps(record).encode(), "L1", DEMO)


def test_official_signed():
    np = Nanopub(rdf=CASES / "aida1.trig")
    assert np.is_valid and np.has_valid_signature and np.has_valid_trusty


@pytest.mark.parametrize("filename", ["emptyprov.trig", "simple1-invalid-rsa.trig"])
def test_official_invalid(filename):
    from nanopub.utils import MalformedNanopubError
    with pytest.raises((ValueError, MalformedNanopubError)):
        np = Nanopub(rdf=CASES / filename)
        assert np.is_valid and np.has_valid_signature and np.has_valid_trusty


def test_verdict_projection_and_rights():
    data = {"type": "LeimaCitationVerdict", "schema_version": "0.1", "claim": "Sample claim",
            "source": {"url": "https://example.org/source", "access": "public",
                       "provenance": "agent_supplied", "cited_passage": "sample"},
            "verdict": {"nature": "ai_assessment", "category": "matches", "summary": "Sample",
                        "model": "test-model"},
            "evidence": {"input_hash": "1" * 64, "verdict_hash": "2" * 64}}
    raw = json.dumps(data).encode()
    for limit, rights in ((10, None), (3, "https://example.org/license")):
        with pytest.raises(ValueError, match="Excerpt"):
            export(raw, "", DEMO, quote_limit=limit, quote_rights=rights)
    result = export(raw, "", DEMO, quote_limit=6, quote_rights="https://example.org/license")
    assert result.assertion.value(result.namespace["observation"], L.acquisitionMethod) == Literal("agent_supplied")
    assert result.assertion.value(result.namespace["assessment"], L.reviewModel) == Literal("test-model")


def test_failed_test_registry_cannot_trigger_production(monkeypatch):
    from nanopub.definitions import TEST_NANOPUB_REGISTRY_URL
    from types import SimpleNamespace
    requests_made = []

    def fail(url, **kwargs):
        requests_made.append(url)
        assert not kwargs["allow_redirects"]
        return SimpleNamespace(status_code=503)

    monkeypatch.setattr("requests.post", fail)
    signed = Nanopub(rdf=EXAMPLE / "L1.trig")
    with pytest.raises(RuntimeError, match="503"):
        publish(signed, "test", signed.source_uri)
    assert requests_made == [TEST_NANOPUB_REGISTRY_URL]


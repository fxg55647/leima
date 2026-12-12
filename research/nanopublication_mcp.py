"""Optional local read/prepare MCP server. Run in the integration environment."""
import hashlib
import re

import requests
from mcp.server.fastmcp import FastMCP
from nanopub import Nanopub
from nanopub.definitions import NANOPUB_REGISTRY_URLS, TEST_NANOPUB_REGISTRY_URL
from rdflib import Dataset

from research.nanopublication import export

server = FastMCP("Leima nanopublications")


@server.tool()
def export_nanopublication(research_json: str, package_uri: str, stamp_id: str) -> dict:
    """Prepare unsigned TriG from exact UTF-8 research JSON supplied by the caller."""
    raw = research_json.encode()
    record = export(raw, stamp_id, package_uri)
    return {"trig": record.serialize(), "package_sha256": hashlib.sha256(raw).hexdigest()}


@server.tool()
def get_nanopublication(artifact_code: str, test_network: bool = True) -> dict:
    """Import a signed external record with its original URI and provenance graphs."""
    if not re.fullmatch(r"RA[A-Za-z0-9_-]{43}", artifact_code):
        raise ValueError("Expected a trusty artifact code")
    registry = TEST_NANOPUB_REGISTRY_URL if test_network else NANOPUB_REGISTRY_URLS[0]
    response = requests.get(registry + artifact_code + ".trig", timeout=30, allow_redirects=False)
    if response.status_code != 200:
        raise ValueError(f"Registry returned HTTP {response.status_code}")
    record = Nanopub(rdf=Dataset().parse(data=response.content, format="trig"))
    if not (record.source_uri and record.source_uri.endswith(artifact_code)
            and record.is_valid and record.has_valid_signature and record.has_valid_trusty):
        raise ValueError("Invalid signed record or unexpected artifact")
    return {"uri": record.source_uri, "origin": "external_registry", "trig": record.serialize(),
            "signature_verified": True, "semantic_review_by_importer": False}


if __name__ == "__main__":
    server.run()

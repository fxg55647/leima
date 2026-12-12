"""Inspect FORRT's installed MCP tools; save provenance alongside lookup results."""
import argparse
from datetime import datetime, timezone
from importlib.metadata import version
import json
from pathlib import Path


def main():
    from forrt_research_mcp.server import constellation, list_schemas, template_fields, vocabulary

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("uri")
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    result = {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "version": version("forrt-research-mcp"),
        "uri": args.uri,
        "schemas": list_schemas(),
        "quote": template_fields("quote", live=True),
        "citation_relations": vocabulary("cito_relation", live=True),
        "discovery": constellation(args.uri, depth=1),
    }
    args.report.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()

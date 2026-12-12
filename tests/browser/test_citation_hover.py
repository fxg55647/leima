"""Load the unpacked extension in Chromium and supply a deterministic Irys record."""
import json
from pathlib import Path

import pytest
from playwright.sync_api import expect, sync_playwright


@pytest.mark.browser
def test_hover_checks_hashes_independently_of_verdict(tmp_path):
    extension = Path(__file__).resolve().parents[2] / "browser-extension"
    tx = "z" * 43
    gateway = "https://gateway.irys.xyz/" + tx
    source, verdict = "a" * 64, "b" * 64
    citation = {
        "type": "LeimaCitationVerdict", "schema_version": "0.1",
        "verdict": {"category": "Does not match"},
        "evidence": {"nature": "hash_commitment", "arweave_tx": tx,
                     "input_hash": source, "verdict_hash": verdict},
    }
    files = {"verdict." + ext: "sha256:" + verdict for ext in ("pdf", "json", "html", "txt")}
    files["source.pdf"] = "sha256:" + source
    record = {"stamp_format_version": 2, "source_file": "source.pdf", "files": files}
    with sync_playwright() as pw:
        context = pw.chromium.launch_persistent_context(
            tmp_path, channel="chromium", args=[
                f"--load-extension={extension}", f"--disable-extensions-except={extension}"])
        context.route(gateway, lambda route: route.fulfill(json=record))
        page = context.new_page()
        page.route("https://example.test/", lambda route: route.fulfill(
            content_type="text/html", body='<a href="#src" data-leima-ref="r">[1]</a>'
            f'<script id="r" type="application/json">{json.dumps(citation)}</script>'))
        page.goto("https://example.test/")
        link, badge = page.get_by_role("link"), page.get_by_role("status")
        link.hover()
        expect(badge).to_contain_text("tiivisteet täsmäävät")
        page.mouse.move(150, 100)
        expect(badge).to_have_count(0)
        files["source.pdf"] = "sha256:" + verdict
        page.keyboard.press("Tab")
        expect(badge).to_contain_text("ei täsmää")
        link.blur()
        context.unroute(gateway)
        context.route(gateway, lambda route: route.abort())
        link.hover()
        expect(badge).to_contain_text("tarkistus ei onnistunut")
        context.close()

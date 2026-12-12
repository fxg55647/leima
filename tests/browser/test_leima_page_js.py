"""The Android page script (android/app/src/main/assets/leima_page.js) run in real Chromium."""
import json
from pathlib import Path

import pytest

pytestmark = pytest.mark.browser

SCRIPT = (Path(__file__).resolve().parents[2] / "android/app/src/main/assets/leima_page.js").read_text("utf-8")
KEY = "__leima_test_key"

PAGE = """<!DOCTYPE html><html><head><title>Test form</title><meta name="csrf-token" content="secret-csrf"></head>
<body>
  <h1>Kirjaudu</h1>
  <p>Visible paragraph text.</p>
  <a href="/next">Seuraava sivu</a>
  <label for="user">Käyttäjä</label><input id="user" value="matti">
  <input id="pw" type="password" value="hunter2" aria-label="Salasana">
  <input id="otp" autocomplete="one-time-code" value="123456" aria-label="Koodi">
  <input type="hidden" name="csrf" value="hidden-token">
  <textarea id="note" aria-label="Viesti"></textarea>
  <button id="go" onclick="document.body.dataset.clicked='yes'">Lähetä</button>
  <button disabled>Pois käytöstä</button>
  <div style="display:none"><button>Piilotettu</button></div>
  <input type="checkbox" id="agree" checked aria-label="Hyväksyn">
  <iframe src="https://example.com/"></iframe>
  <canvas></canvas>
</body></html>"""


@pytest.fixture
def page():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page()
        page.route("**/*", lambda route: route.fulfill(body="<html><body>frame</body></html>", content_type="text/html"))
        page.set_content(PAGE)
        yield page
        browser.close()


def run(page, command, **args):
    return json.loads(page.evaluate(f"([c, a]) => ({SCRIPT})(c, a)", [command, {"key": KEY, **args}]))


def by_name(observation, name):
    return next(e for e in observation["elements"] if e["name"] == name)


def test_observe_lists_visible_interactive_elements_without_secrets(page):
    obs = run(page, "observe", observation_id="obs_1")
    names = [e["name"] for e in obs["elements"]]
    assert obs["title"] == "Test form" and "Visible paragraph text." in obs["visible_text"]
    assert {"Seuraava sivu", "Käyttäjä", "Salasana", "Koodi", "Viesti", "Lähetä", "Pois käytöstä", "Hyväksyn"} <= set(names)
    assert "Piilotettu" not in names
    assert by_name(obs, "Käyttäjä")["value"] == "matti"
    password = by_name(obs, "Salasana")
    assert password["sensitive"] and password["has_value"] and "value" not in password
    assert by_name(obs, "Koodi")["sensitive"]
    assert by_name(obs, "Pois käytöstä")["enabled"] is False
    assert by_name(obs, "Hyväksyn")["checked"] is True
    assert by_name(obs, "Seuraava sivu")["role"] == "link"
    serialized = json.dumps(obs)
    assert "hunter2" not in serialized and "123456" not in serialized and "hidden-token" not in serialized
    codes = {limitation["code"] for limitation in obs["limitations"]}
    assert {"CROSS_ORIGIN_IFRAMES", "CANVAS"} <= codes or {"IFRAMES_NOT_TRAVERSED", "CANVAS"} <= codes


def test_click_and_type_use_the_latest_observation_only(page):
    first = run(page, "observe", observation_id="obs_1")
    go = by_name(first, "Lähetä")["element_id"]
    second = run(page, "observe", observation_id="obs_2")
    assert run(page, "click", observation_id="obs_1", element_id=go) == {"error": "STALE_OBSERVATION"}
    assert run(page, "click", observation_id="obs_2", element_id=by_name(second, "Lähetä")["element_id"])["ok"]
    assert page.evaluate("document.body.dataset.clicked") == "yes"
    assert run(page, "click", observation_id="obs_2", element_id="el_999") == {"error": "UNKNOWN_ELEMENT"}
    assert run(page, "click", observation_id="obs_2", element_id=by_name(second, "Pois käytöstä")["element_id"]) == {"error": "ELEMENT_DISABLED"}

    user = by_name(second, "Käyttäjä")["element_id"]
    page.evaluate("document.getElementById('user').addEventListener('input', () => document.body.dataset.input = 'seen')")
    assert run(page, "type", observation_id="obs_2", element_id=user, text="liisa", replace=True)["ok"]
    assert page.evaluate("document.getElementById('user').value") == "liisa"
    assert page.evaluate("document.body.dataset.input") == "seen"
    assert run(page, "type", observation_id="obs_2", element_id=user, text="!", replace=False)["ok"]
    assert page.evaluate("document.getElementById('user').value") == "liisa!"
    assert run(page, "type", observation_id="obs_2", element_id=by_name(second, "Salasana")["element_id"], text="x", replace=True) == {"error": "SENSITIVE_FIELD"}
    assert run(page, "type", observation_id="obs_2", element_id=by_name(second, "Lähetä")["element_id"], text="x", replace=True) == {"error": "NOT_TEXT_INPUT"}


def test_removed_element_is_stale(page):
    obs = run(page, "observe", observation_id="obs_1")
    page.evaluate("document.getElementById('go').remove()")
    assert run(page, "click", observation_id="obs_1", element_id=by_name(obs, "Lähetä")["element_id"])["error"] == "STALE_OBSERVATION"


def test_masks_cover_sensitive_fields(page):
    result = run(page, "masks")
    assert len(result["rects"]) == 2  # password + one-time-code
    assert all(r["width"] > 0 and r["height"] > 0 for r in result["rects"])
    assert result["viewport"]["width"] > 0
    assert result["unmaskable_frames"] == 1  # the cross-origin example.com frame


def test_dom_snapshot_redacts_secrets(page):
    page.evaluate("document.getElementById('pw').setAttribute('value', 'attr-secret')")
    result = run(page, "dom")
    html = result["html"]
    assert html.startswith("<!DOCTYPE html>") and "Visible paragraph text." in html
    for secret in ("attr-secret", "hunter2", "hidden-token", "secret-csrf"):
        assert secret not in html
    assert result["redactions"]["sensitive_inputs"] >= 1 and result["redactions"]["hidden_inputs"] == 1
    assert result["redactions"]["csrf_meta"] == 1


def test_element_store_is_not_enumerable(page):
    run(page, "observe", observation_id="obs_1")
    assert page.evaluate(f"Object.keys(window).includes('{KEY}')") is False


def test_human_action_hints(page):
    hints = {h["code"] for h in run(page, "observe", observation_id="obs_1")["human_action_hints"]}
    assert hints == {"LOGIN_FORM", "ONE_TIME_CODE"}
    page.set_content('<div class="g-recaptcha" data-sitekey="x"></div><p>Plain page</p>')
    assert [h["code"] for h in run(page, "observe", observation_id="obs_2")["human_action_hints"]] == ["CAPTCHA"]
    page.set_content("<p>Nothing to do</p>")
    assert run(page, "observe", observation_id="obs_3")["human_action_hints"] == []


FRAMED = """<!DOCTYPE html><html><body style="margin:0">
<iframe id="outer" style="position:absolute;left:40px;top:100px;width:400px;height:300px;border:5px solid black"
  srcdoc="<body style='margin:0'><input type='password' style='position:absolute;left:10px;top:20px;width:100px;height:30px'>
  <iframe style='position:absolute;left:0;top:100px;width:300px;height:100px;border:0'
    srcdoc=&quot;<body style='margin:0'><input autocomplete='one-time-code' style='position:absolute;left:7px;top:9px;width:50px;height:20px'></body>&quot;></iframe></body>"></iframe>
</body></html>"""


def test_masks_reach_into_same_origin_frames(page):
    page.set_content(FRAMED)
    page.wait_for_function("() => { const d = document.getElementById('outer').contentDocument;"
                           " const inner = d && d.querySelector('iframe'); return inner && inner.contentDocument"
                           " && inner.contentDocument.querySelector('input'); }")
    result = run(page, "masks")
    assert result["unmaskable_frames"] == 0
    rects = sorted((round(r["x"]), round(r["y"]), r["width"], r["height"]) for r in result["rects"])
    # outer frame content starts at (45, 105): its border is 5 px. Sizes include the inputs' own
    # default padding and border, so they are at least the declared CSS size.
    assert [(x, y) for x, y, _, _ in rects] == [(45 + 7, 105 + 100 + 9), (45 + 10, 105 + 20)]
    assert rects[0][2] >= 50 and rects[0][3] >= 20 and rects[1][2] >= 100 and rects[1][3] >= 30


def test_object_and_embed_block_masking(page):
    page.set_content('<embed src="https://example.com/x.pdf" style="width:200px;height:200px">')
    assert run(page, "masks")["unmaskable_frames"] == 1


def test_relabelled_element_is_stale(page):
    page.set_content('<button id="b" onclick="document.body.dataset.clicked=this.textContent">Preview</button>')
    obs = run(page, "observe", observation_id="obs_1")
    element = by_name(obs, "Preview")["element_id"]
    page.evaluate("document.getElementById('b').textContent = 'Delete'")
    result = run(page, "click", observation_id="obs_1", element_id=element)
    assert result["error"] == "STALE_OBSERVATION" and "changed" in result["detail"]
    assert page.evaluate("document.body.dataset.clicked") is None


def test_long_text_is_paged_and_capture_keeps_the_tail(page):
    text = "A" * 50000 + "TAIL" * 2500
    page.set_content("<body><p>" + text + "</p></body>")
    first = run(page, "observe", observation_id="first")
    assert first["visible_text"] == text[:50000]
    assert first["text_total_length"] == len(text)
    assert first["next_text_offset"] == 50000
    second = run(page, "observe", observation_id="second", text_offset=50000)
    assert first["visible_text"] + second["visible_text"] == text
    assert second["next_text_offset"] is None
    full = run(page, "observe", observation_id="capture", capture_full_text=True)
    assert full["visible_text"] == text and full["next_text_offset"] is None
    assert not any(x["code"] in {"TEXT_TRUNCATED", "TEXT_PAGED"} for x in full["limitations"])


@pytest.mark.parametrize("params", [{"text_offset": -1}, {"text_limit": 0}, {"text_limit": 50001}, {"text_offset": 1.5}])
def test_invalid_text_paging_is_rejected(page, params):
    assert run(page, "observe", observation_id="invalid", **params)["error"] == "BAD_REQUEST"

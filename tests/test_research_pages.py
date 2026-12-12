import hashlib
import io
import json
import zipfile


def test_research_library(client):
    listing = client.get("/research")
    assert listing.status_code == 200
    for slug in ("japan-americas", "example"):
        url = "/research/" + slug
        assert f'href="{url}"' in listing.text
        article = client.get(url)
        audit = client.get(url + "/audit")
        assert article.status_code == audit.status_code == 200
        assert "Työmäärä ja kustannukset" not in article.text
        assert "Työmäärä ja kustannukset" in audit.text
        assert f'href="{url}/package.zip"' in audit.text
        package = client.get(url + "/package.zip")
        assert package.status_code == 200
        with zipfile.ZipFile(io.BytesIO(package.content)) as archive:
            manifest = json.loads(archive.read("release-manifest.json"))
            assert "index.html" in manifest["files"]
            for name, digest in manifest["files"].items():
                assert hashlib.sha256(archive.read(name)).hexdigest() == digest
            title = json.loads(archive.read("research.json"))["title"]
            assert title in article.text and title in audit.text
    assert 'href="https://www.finlex.fi/fi/lainsaadanto/1999/731"' in article.text
    assert "Lähdekritiikki:" in audit.text


def test_unlisted_study(client):
    for suffix in ("", "/audit", "/package.zip"):
        assert client.get("/research/private" + suffix).status_code == 404


def test_research_html_filtered(client, app_module, monkeypatch):
    monkeypatch.setattr(app_module.research_build, "text_view",
                        lambda *_: '<script>alert(1)</script>\n\n[x](javascript:alert(2))')
    article = client.get("/research/example").text.split("<article>")[1].split("</article>")[0]
    assert "<script" not in article and "javascript:" not in article


def test_companion_reader(client, app_module, monkeypatch):
    from pathlib import Path
    import re
    import pytest
    slug = 'bombardier-beetle'
    root = Path(app_module.__file__).parent / 'research' / slug
    if not (root / 'reader.json').exists():
        pytest.skip('Local study unavailable')
    monkeypatch.setitem(app_module._STUDIES, slug, 'Luonnos')
    url = '/research/' + slug
    page = client.get(url).text
    assert 'Tiivistelmä' in page and '<table>' in page and 'Kirjallisuus' in page
    assert 'srcdoc=' not in page and 'model_sanity_check.py' not in page
    assert 'srcdoc=' in client.get(url + '/sources').text
    assert 'Päättelyn arviointi' in client.get(url + '/reviews').text
    assert 'Lähtöversion väitteet' in client.get(url + '/audit').text
    appendix = client.get(url + '/appendix').text
    assert 'W0 = 1 - p' in appendix and 'data:image/svg+xml;base64,' in appendix
    for document in (page, appendix):
        article = document.split('<article', 1)[1].split('</article>')[0]
        for anchor in re.findall(r'href="#([^"]+)"', article):
            assert f'id="{anchor}"' in article
    with zipfile.ZipFile(io.BytesIO(client.get(url + '/package.zip').content)) as archive:
        for name in app_module.research_reader.companions(root):
            assert archive.read('materials/' + name) == (root / name).read_bytes()

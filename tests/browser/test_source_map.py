"""Offline map interaction, safe labels and mobile geometry in real Chromium."""
import json
from pathlib import Path

import pytest

from research.source_map import build

pytestmark = pytest.mark.browser


@pytest.fixture
def map_page(tmp_path):
    from playwright.sync_api import sync_playwright
    # A bounded self-contained fixture; does not depend on the local beetle draft.
    proof = dict(basis_url='https://example.org/one', locator='Authors', scope='Metadata', checked_on='2026-12-05')
    detail = dict(proof, label='First', topic='Chemistry', doi='10.1234/a', availability='available',
                  reading='partial', reading_scope='Abstract only', next_action='Read methods',
                  authors=['P1'], authors_complete=True)
    r = dict(id='demo', title='Research', question='Question', sources=[
        dict(id='S1', title='</script><img src=x onerror=alert(1)>', url='https://example.org/one', access='public')], claims=[])
    c = dict(schema_version=1, research_id='demo', people=[dict(id='P1', name='Researcher')],
             source_details={'S1': detail, 'R1': dict(detail, label='Second', topic='Anatomy',
                doi='10.1234/b', availability='needs_human', reading='not_read', authors=[], authors_complete=False)},
             additional_sources=[dict(id='R1', title='Reference', url='https://example.org/two', access='public', **proof)],
             citations=[dict(**{'from': 'S1', 'to': 'R1'}, **proof)])
    for name, value in [('research', r), ('catalog', c)]:
        (tmp_path / (name + '.json')).write_text(json.dumps(value))
    output = tmp_path / 'map.html'
    build(tmp_path / 'research.json', tmp_path / 'catalog.json', output)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page()
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(output.as_uri())
        yield page
        assert not errors
        browser.close()


def test_selection_filters_directory_and_literal_text(map_page):
    page = map_page
    assert page.locator('#detail h2').inner_text() == '</script><img src=x onerror=alert(1)>'
    assert page.locator('#detail img').count() == 0
    page.locator('#node-R1').click()
    assert page.locator('#detail h2').inner_text() == 'Reference'
    assert 'Tarvitsee ihmisen' in page.locator('#detail').inner_text()
    page.locator('#availability').select_option('needs_human')
    assert page.locator('.node').count() == 1
    page.locator('#source-query').fill('NO_MATCH')
    assert page.locator('.node').count() == 0
    assert 'Ei valittua' in page.locator('#detail').inner_text()
    page.locator('#person-P1 button').click()
    assert page.locator('#detail h2').inner_text().startswith('</script>')
    assert page.locator('.node').count() == 2
    page.locator('#people-query').fill('NO_MATCH')
    assert page.locator('.person').count() == 0


@pytest.mark.parametrize('width', [320, 736, 1200])
def test_no_horizontal_overflow(map_page, width):
    page = map_page
    page.set_viewport_size({'width': width, 'height': 850})
    assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
    assert page.locator('#node-S1').is_visible()
    assert page.locator('#node-R1').is_visible()

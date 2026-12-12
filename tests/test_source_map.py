import copy
import json

import pytest

from research.source_map import build, compile_map


def sample():
    research = {'id': 'demo', 'title': 'Research', 'question': 'Question',
                'sources': [{'id': 'S1', 'title': 'First', 'url': 'https://example.org/1', 'access': 'public'}],
                'claims': [{'id': 'C1', 'text': 'Claim', 'evidence': [
                    {'source': 'S1', 'relation': 'CONTEXT', 'rationale': 'Context only'}]}]}
    provenance = {'basis_url': 'https://example.org/1', 'locator': 'References 1',
                  'scope': 'Only metadata checked', 'checked_on': '2026-12-05'}
    detail = dict(provenance, label='First', topic='Chemistry', doi='10.1234/first',
                  availability='available', reading='partial', reading_scope='Abstract only',
                  next_action='Read methods', authors=['P1'], authors_complete=True)
    catalog = {'schema_version': 1, 'research_id': 'demo',
               'people': [{'id': 'P1', 'name': 'Researcher'}],
               'additional_sources': [{'id': 'R1', 'title': 'Reference', 'url': 'https://example.org/2',
                                       'access': 'public', **provenance}],
               'source_details': {'S1': detail, 'R1': dict(detail, label='Second', doi='10.1234/second',
                    reading='not_read', authors=[], authors_complete=False)},
               'citations': [{'from': 'S1', 'to': 'R1', **provenance}]}
    return research, catalog


def test_metadata_check_does_not_promote_reading_or_claim_support():
    research, catalog = sample()
    data = compile_map(research, catalog)
    assert data['sources'][1]['reading'] == 'not_read'
    assert data['claims']['S1'][0]['relation'] == 'CONTEXT'
    assert data['claims']['R1'] == []


@pytest.mark.parametrize('mutation', [
    lambda r, c: c['source_details']['S1'].update(authors=['missing']),
    lambda r, c: c['citations'][0].update(to='missing'),
    lambda r, c: c['source_details'].pop('R1'),
    lambda r, c: c['source_details']['R1'].update(doi='10.1234/FIRST'),
    lambda r, c: c['source_details']['S1'].update(reading='verified'),
    lambda r, c: c['source_details']['S1'].update(checked_on='yesterday'),
    lambda r, c: c['citations'][0].update(locator=''),
    lambda r, c: c['people'].append(copy.deepcopy(c['people'][0])),
    lambda r, c: c['additional_sources'][0].update(access='restricted'),
    lambda r, c: r['sources'][0].update(access='restricted'),
    lambda r, c: r['sources'][0].update(url='javascript:alert(1)'),
    lambda r, c: c['citations'].append(copy.deepcopy(c['citations'][0])),
])
def test_invalid_or_unpublishable_records_fail(mutation):
    research, catalog = sample()
    mutation(research, catalog)
    with pytest.raises(ValueError):
        compile_map(research, catalog)


def test_graph_can_have_a_citation_cycle_without_duplication():
    r, c = sample()
    c['citations'].append(dict(c['citations'][0], **{'from': 'R1', 'to': 'S1'}))
    assert len(compile_map(r, c)['citations']) == 2


def test_export_whitelists_fields_and_escapes_embedded_script(tmp_path):
    r, c = sample()
    r['sources'][0]['title'] = '</script><img src=x onerror=alert(1)>'
    c['people'][0]['private_note'] = 'DO_NOT_PUBLISH'
    c['source_details']['S1']['private_repo'] = 'DO_NOT_PUBLISH'
    paths = [tmp_path / 'research.json', tmp_path / 'catalog.json']
    for path, data in zip(paths, [r, c]):
        path.write_text(json.dumps(data))
    output = tmp_path / 'map.html'
    build(*paths, output)
    raw = output.read_text(encoding='utf-8')
    assert '</script><img' not in raw
    assert '\\u003c/script' in raw
    assert 'DO_NOT_PUBLISH' not in raw
    initial = output.read_bytes()
    build(*paths, output)
    assert output.read_bytes() == initial
    with pytest.raises(ValueError):
        build(*paths, paths[0])

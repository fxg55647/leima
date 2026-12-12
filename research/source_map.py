"""Build a public, offline source map and a publication-based people directory."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

STATES = {
    'availability': {'unknown', 'queued', 'available', 'stored', 'needs_human'},
    'reading': {'not_read', 'partial', 'read'},
}


def text(value):
    return isinstance(value, str) and bool(value.strip())


def url(value):
    parsed = urlsplit(value)
    if parsed.scheme != 'https' or not parsed.netloc or parsed.username or parsed.password:
        raise ValueError('Public provenance requires an HTTPS URL without credentials')


def provenance(record):
    for key in ('basis_url', 'locator', 'scope'):
        if not text(record.get(key)):
            raise ValueError('Missing provenance ' + key)
    url(record['basis_url'])
    date.fromisoformat(record['checked_on'])


def compile_map(research, catalog):
    if catalog.get('schema_version') != 1 or catalog.get('research_id') != research['id']:
        raise ValueError('Catalog schema/research mismatch')
    ids = set()

    def unique(ident):
        if not isinstance(ident, str) or not re.fullmatch(r'[A-Za-z][A-Za-z0-9_-]*', ident) or ident in ids:
            raise ValueError('Invalid or duplicate ID')
        ids.add(ident)

    sources = []
    for source in research['sources']:
        sources.append({k: source[k] for k in ('id', 'title', 'url')} | {'primary': True})
    for source in catalog['additional_sources']:
        if source.get('access') != 'public':
            raise ValueError('Public map refuses restricted source metadata')
        provenance(source)
        sources.append({k: source[k] for k in ('id', 'title', 'url')} | {'primary': False})
    source_ids = {s['id'] for s in sources}
    if set(catalog['source_details']) != source_ids:
        raise ValueError('Every source needs exactly one detail record')
    people = []
    for person in catalog['people']:
        unique(person['id'])
        if not text(person.get('name')):
            raise ValueError('Person needs a display name')
        # Reject arbitrary notes, contact details or private affiliations on export.
        people.append({k: person[k] for k in ('id', 'name')})
    person_ids = {p['id'] for p in people}
    for source in sources:
        unique(source['id'])
        url(source['url'])
        if not text(source['title']):
            raise ValueError('Source title missing')
        if source['primary'] and next(s for s in research['sources'] if s['id'] == source['id']).get('access') != 'public':
            raise ValueError('Public map refuses restricted source metadata')
        detail = catalog['source_details'][source['id']]
        for field, values in STATES.items():
            if detail.get(field) not in values:
                raise ValueError('Unknown source state')
        for key in ('label', 'topic', 'reading_scope', 'next_action'):
            if not text(detail.get(key)):
                raise ValueError('Missing source detail: ' + key)
        provenance(detail)
        doi = detail.get('doi')
        if doi and (not isinstance(doi, str) or not re.fullmatch(r'10\.\d{4,9}/\S+', doi)):
            raise ValueError('Invalid DOI')
        for author in detail['authors']:
            if author not in person_ids:
                raise ValueError('Unknown author')
        if len(set(detail['authors'])) != len(detail['authors']):
            raise ValueError('Duplicate author')
        if not isinstance(detail.get('authors_complete'), bool):
            raise ValueError('Author completeness must be explicit')
        source.update({k: detail[k] for k in (
            'label', 'topic', 'availability', 'reading', 'reading_scope', 'next_action',
            'authors', 'authors_complete', 'basis_url', 'locator', 'scope', 'checked_on')})
        source['doi'] = doi
    dois = [s['doi'].lower() for s in sources if s['doi']]
    if len(set(dois)) != len(dois):
        raise ValueError('Duplicate DOI: merge the source records')
    citations, edge_ids = [], set()
    for edge in catalog['citations']:
        if edge['from'] not in source_ids or edge['to'] not in source_ids or edge['from'] == edge['to']:
            raise ValueError('Invalid citation endpoint')
        pair = (edge['from'], edge['to'])
        if pair in edge_ids:
            raise ValueError('Duplicate citation')
        edge_ids.add(pair)
        provenance(edge)
        citations.append({k: edge[k] for k in ('from', 'to', 'basis_url', 'locator', 'scope', 'checked_on')})
    # Cycles are allowed: citations form a graph, not an asserted evolutionary tree.
    claims = {s: [] for s in source_ids}
    for claim in research['claims']:
        for edge in claim.get('evidence', []):
            if edge['source'] not in claims:
                raise ValueError('Unknown claim source')
            claims[edge['source']].append({k: edge[k] for k in ('relation', 'rationale')} |
                                          {'id': claim['id'], 'text': claim['text']})
    return {'title': research['title'], 'question': research['question'],
            'sources': sources, 'people': people, 'citations': citations, 'claims': claims,
            'updated_on': max(s['checked_on'] for s in sources)}


def render(data):
    template = Path(__file__).with_name('source_map.html').read_text(encoding='utf-8')
    raw = json.dumps(data, ensure_ascii=False).replace('&', '\\u0026').replace('<', '\\u003c').replace('>', '\\u003e')
    return template.replace('__SOURCE_MAP_DATA__', raw)


def build(research_path, catalog_path, output):
    research = json.loads(Path(research_path).read_text(encoding='utf-8'))
    catalog = json.loads(Path(catalog_path).read_text(encoding='utf-8'))
    data = compile_map(research, catalog)
    rendered = render(data)
    output = Path(output)
    if output.resolve() in (Path(research_path).resolve(), Path(catalog_path).resolve()):
        raise ValueError('Output must not overwrite input')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(rendered, encoding='utf-8', newline='\n')
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('research', type=Path)
    parser.add_argument('catalog', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    data = build(args.research, args.catalog, args.out)
    print(f"Built source map: {len(data['sources'])} sources, {len(data['people'])} people: {args.out}")


if __name__ == '__main__':
    main()

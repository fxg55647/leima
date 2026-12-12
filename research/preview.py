"""Run from the repository root with python -m research.preview."""
import os
import re
from pathlib import Path


def main():
    os.environ['PYTHON_DOTENV_DISABLED'] = '1'
    os.environ['LEIMA_BEETLE_PREVIEW'] = '1'
    from fastapi.testclient import TestClient
    from main import app, _STUDIES

    out = Path('work/research-library-preview')
    out.mkdir(parents=True, exist_ok=True)
    paths = {'/research': 'index.html'}
    for slug in _STUDIES:
        if (Path('research') / slug / 'reader.json').exists():
            for section in ('sources', 'reviews', 'appendix'):
                paths[f'/research/{slug}/{section}'] = f'{slug}-{section}.html'
        for suffix, ext in [('', '.html'), ('/audit', '-audit.html'), ('/package.zip', '.zip')]:
            paths['/research/' + slug + suffix] = slug + ext
    with TestClient(app) as client:
        for path, name in paths.items():
            response = client.get(path)
            response.raise_for_status()
            if name.endswith('.zip'):
                (out / name).write_bytes(response.content)
                continue
            # Keep the sandboxed source map in srcdoc, omit live site scripts.
            page = re.sub(r'<script\b.*?</script>', '', response.text, flags=re.S)
            for url, target in paths.items():
                page = page.replace('href="' + url + '"', 'href="' + target + '"')
            (out / name).write_text(page, encoding='utf8')
    print((out / 'index.html').resolve())


if __name__ == '__main__':
    main()

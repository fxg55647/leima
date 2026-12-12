"""Render explicitly selected companion documents alongside a research package."""
import base64
import json
import re
from html import escape
from pathlib import Path

import bleach
import markdown

from research import build, source_map


def companions(root):
    manifest = root / 'reader.json'
    if not manifest.exists():
        return {}
    spec = json.loads(manifest.read_text(encoding='utf8'))
    names = [spec['article']] + [name for _, _, name in spec['chapters']] + spec.get('attachments', [])
    if 'figure' in spec:
        names.append(spec['figure'][2])
    files = {'reader.json': manifest.read_bytes()}
    for name in names:
        if Path(name).name != name or (root / name).resolve().parent != root.resolve():
            raise ValueError('Companion files must be local to the study')
        files[name] = (root / name).read_bytes()
    return files


def reader(root, data, view):
    files = companions(root)
    if not files:
        return None
    spec = json.loads(files['reader.json'])
    if view == 'article':
        html = markdown.markdown(files[spec['article']].decode('utf8'), extensions=['tables'])
        return dict(article=bleach.clean(html, tags=['h1','h2','p','em','strong','table','thead',
                    'tbody','tr','td','th','a'], attributes={'a':['href']}, strip=True))
    anchors = {name: key for key, _, name in spec['chapters']}
    attachments = []
    for i, name in enumerate(spec.get('attachments', [])):
        anchors[name] = f'file-{i}'
        attachments.append((anchors[name], name, files[name].decode('utf8')))
    chapters = []
    for key, title, name in spec['chapters']:
        if key not in spec['views'][view]:
            continue
        chapter = dict(key=key, title=title, links=[])
        if name == 'source-catalog.json':
            chapter['map_html'] = source_map.render(source_map.compile_map(data, json.loads(files[name])))
        else:
            raw = files[name].decode('utf8')
            if name.endswith('.json'):
                raw = build.text_view(json.loads(raw))
            for filename, anchor in anchors.items():
                raw = raw.replace('](' + filename + ')', '](#' + anchor + ')')
            md = markdown.Markdown(extensions=['tables', 'fenced_code', 'toc', 'sane_lists'],
                                   extension_configs={'toc': {'baselevel': 2}})
            html = bleach.clean(md.convert(raw), strip=True, tags=[
                'p','strong','em','ul','ol','li','blockquote','code','pre','br','hr',
                'h2','h3','h4','h5','h6','a','table','thead','tbody','th','tr','td'],
                attributes={'a':['href']}, protocols=['https','http'])
            count = 0

            def heading(match):
                nonlocal count
                count += 1
                level, label = match.groups()
                anchor = f'{key}-{count}'
                plain = bleach.clean(label, tags=[], strip=True)
                outline = spec.get('outline', {})
                if key in outline and (level == '3' or label.startswith(tuple(outline[key]))):
                    chapter['links'].append((anchor, plain))
                result = f'<h{level} id="{escape(anchor)}">{label}</h{level}>'
                figure = spec.get('figure')
                if figure and [key, label] == figure[:2]:
                    image = base64.b64encode(files[figure[2]]).decode()
                    caption = escape(figure[3])
                    result += f'<figure><img alt="{caption}" src="data:image/svg+xml;base64,{image}"><figcaption>{caption}</figcaption></figure>'
                return result

            chapter['html'] = re.sub(r'<h([234])>(.*?)</h\1>', heading, html, flags=re.S)
        chapters.append(chapter)
    return dict(chapters=chapters, attachments=attachments if view == 'appendix' else [])

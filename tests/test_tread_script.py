"""Execute the actual scheduled script with fake HTTP and temporary output."""
from datetime import datetime, timezone
import json
from pathlib import Path
import runpy
from types import SimpleNamespace
import pytest
import requests

SCRIPT = Path(__file__).resolve().parents[1] / 'tread_check.py'
SHA = 'a' * 40


@pytest.mark.parametrize('scenario,expected', [
    ('healthy', True), ('mismatch', False), ('deploying', False), ('no_prior', None), ('wrong_review', None), ('same_run', None),
    ('github_down', None), ('stale_cron', False), ('disabled_workflow', False),
    ('production_behind_previews', True),
])
def test_scheduled_status(monkeypatch, tmp_path, scenario, expected):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv('GITHUB_RUN_ID', '42')
    for key, value in {'VERCEL_TOKEN': 'test', 'VERCEL_PROJECT_ID': 'test',
                       'GITHUB_REPO': 'fxg55647/leima', 'GITHUB_BRANCH': 'main'}.items():
        monkeypatch.setenv(key, value)
    def get(url, **kwargs):
        body, status, text = {}, 200, ''
        if 'api.vercel.com' in url:
            live = SHA if scenario != 'mismatch' else 'b'*40
            deployments = [{'state': 'READY', 'target': 'production',
                            'meta': {'githubCommitSha': live}}]
            if scenario == 'deploying':
                deployments[0]['meta']['githubCommitSha'] = 'b'*40
                deployments.insert(0, {'state': 'BUILDING', 'meta': {
                    'githubCommitSha': SHA, 'githubOrg': 'fxg55647',
                    'githubRepo': 'leima', 'githubCommitRef': 'main'}})
            if scenario == 'production_behind_previews':
                # more staging previews since the last production deploy than the "latest" list holds
                deployments = [{'state': 'READY', 'target': None, 'meta': {'githubCommitSha': 'c'*40}}
                               for _ in range(10)] + deployments
            if 'state=READY' in url:
                deployments = [d for d in deployments if d['state'] == 'READY' and d.get('target') == 'production'][:1]
            else:
                deployments = deployments[:10]
            body = {'deployments': deployments}
        elif '/commits/main' in url:
            text = SHA
            status = 503 if scenario == 'github_down' else 200
        elif 'code_review.yml/runs' in url:
            body = {'workflow_runs': [{'status': 'completed', 'conclusion': 'success', 'head_sha': 'b'*40 if scenario == 'wrong_review' else SHA}]}
        elif '/contents/status.json?ref=gh-pages' in url:
            status = 403 if scenario == 'no_prior' else 200
            body = {'actions_run_id': '42' if scenario == 'same_run' else '41',
                    'checked_at': '2000-01-01 00:00:00 UTC' if scenario == 'stale_cron'
                    else datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}
        elif '/actions/workflows/tread.yml' in url:
            body = {'state': 'disabled_manually' if scenario == 'disabled_workflow' else 'active'}
        elif '/deployments' in url:
            body = []
        else:
            raise AssertionError(f'Unexpected URL: {url}')
        return SimpleNamespace(status_code=status, text=text, json=lambda: body,
                               raise_for_status=lambda: None)
    monkeypatch.setattr(requests, 'get', get)
    runpy.run_path(str(SCRIPT), run_name='__main__')
    result = json.loads((tmp_path / 'pages-output/status.json').read_text())
    assert result['ok'] is expected
    assert result['github_commit_unknown'] is (scenario == 'github_down')
    assert result['cron_fresh'] is (None if scenario in ('no_prior', 'same_run') else scenario != 'stale_cron')
    assert result['monitor_files']['tread_check.py']


@pytest.mark.parametrize('reply,success', [
    ('invalid JSON', False), ({'error': 'HTTP 403'}, False),
    ({'compliant': 'false'}, False), ({'compliant': False}, False),
    ({'compliant': True, 'commit': 'b'*40}, False),
    ({'compliant': True, 'rules_url': 'other'}, False),
    ({'compliant': True}, True),
])
def test_review_gate(monkeypatch, tmp_path, reply, success):
    from textwrap import dedent

    workflow = (SCRIPT.parent / '.github/workflows/code_review.yml').read_text(encoding='utf8')
    code = dedent(workflow.split('CR_CHECK: |', 1)[1].split('        run: |', 1)[0])
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv('GITHUB_SHA', SHA)
    monkeypatch.setenv('RULES_URL', 'policy')
    monkeypatch.delenv('GITHUB_STEP_SUMMARY', raising=False)
    payload = reply if isinstance(reply, str) else json.dumps(
        {'commit': SHA, 'rules_url': 'policy', **reply})
    Path('cr_result.json').write_text(payload)
    with pytest.raises(SystemExit) as result:
        exec(code.replace('/tmp/cr_result.json', 'cr_result.json'), {})
    assert (result.value.code == 0) is success


def test_publication_preserves_interruption(monkeypatch, tmp_path):
    import base64

    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv('GITHUB_TOKEN', 'test')
    Path('pages-output').mkdir()
    Path('pages-output/status-log.jsonl').write_text('{"cron_fresh": true}\n')
    blobs = []

    def request(method, url, **kwargs):
        if url.endswith('/git/blobs'):
            blobs.append(base64.b64decode(kwargs['json']['content']))
        return SimpleNamespace(raise_for_status=lambda: None, json=lambda: {
            'object': {'sha': 'base'}, 'tree': {'sha': 'tree'}, 'sha': 'new'})

    def get(url, **kwargs):
        assert url.endswith('status-log.jsonl?ref=base')
        return SimpleNamespace(raise_for_status=lambda: None, content=b'{"cron_fresh": false}\n')

    monkeypatch.setattr(requests, 'request', request)
    monkeypatch.setattr(requests, 'get', get)
    with pytest.raises(SystemExit) as result:
        runpy.run_path(str(SCRIPT.with_name('push_status.py')))
    assert result.value.code == 0
    assert [json.loads(line)['cron_fresh'] for line in blobs[0].splitlines()] == [False, True]

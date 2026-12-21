from types import SimpleNamespace
import pytest

SHA = 'a' * 40


def test_monitor_public_tree_fallback(app_module, monkeypatch):
    monkeypatch.setenv("TREAD_PUBLIC_TREE_FALLBACK", "1")
    calls = []
    tree = [dict(path=p, sha=SHA, type='blob') for p in app_module._MONITOR_PATHS]

    def get(url, headers, timeout):
        calls.append((url, headers.copy()))
        if len(calls) == 1:
            return SimpleNamespace(status_code=403, headers={}, text='Resource not accessible')
        return SimpleNamespace(status_code=200, json=lambda: {'tree': tree})

    monkeypatch.setattr(app_module.http_requests, 'get', get)
    assert app_module._fetch_monitor_hashes('test') == dict.fromkeys(app_module._MONITOR_PATHS, SHA)
    assert calls[0][0] == calls[1][0]
    assert calls[0][1]['Authorization'] == 'Bearer test'
    assert 'Authorization' not in calls[1][1]


@pytest.mark.parametrize('status', [200, 403, 429])
def test_monitor_rejects_partial_tree_and_respects_limits(app_module, monkeypatch, status):
    monkeypatch.setenv("TREAD_PUBLIC_TREE_FALLBACK", "1")
    calls = []

    def get(url, **kwargs):
        calls.append(url)
        return SimpleNamespace(status_code=status, headers={'X-RateLimit-Remaining': '0'},
                               json=lambda: {'tree': [dict(path='main.py', sha=SHA, type='blob'),
                                                     dict(path='tread_check.py', sha=SHA, type='blob')]})

    monkeypatch.setattr(app_module.http_requests, 'get', get)
    assert app_module._fetch_monitor_hashes('test') is None
    assert len(calls) == 1


@pytest.fixture
def monitor(app_module, monkeypatch):
    app = app_module
    for key, value in {'GITHUB_DISPATCH_TOKEN': 'test', 'VERCEL_GIT_PROVIDER': 'github',
                       'VERCEL_GIT_REPO_OWNER': 'fxg55647', 'VERCEL_GIT_REPO_SLUG': 'leima',
                       'VERCEL_GIT_COMMIT_REF': 'main', 'VERCEL_ENV': 'production'}.items():
        monkeypatch.setenv(key, value)
    state = {'authorized': True, 'hashes': {'tread_check.py': 'original'},
             'vercel': (False, SHA, None, True, [], False), 'api_error': False}
    kv = {app._KV_MONITOR_BASELINE: dict(state['hashes'])}
    monkeypatch.setattr(app, '_kv_get', lambda key=app._KV_KEY: kv.get(key))
    monkeypatch.setattr(app, '_kv_set', lambda value, key=app._KV_KEY, **k: kv.update({key: value}))
    monkeypatch.setattr(app, '_fetch_monitor_hashes', lambda token: state['hashes'])
    monkeypatch.setattr(app, '_fetch_vercel_state', lambda: state['vercel'])
    def get(url, params, **kwargs):
        assert '/actions/workflows/code_review.yml/runs' in url
        if state['api_error']:
            raise TimeoutError('GitHub unavailable')
        if 'head_sha' in params:
            assert params['head_sha'] == SHA
            runs = [{'head_sha': SHA, 'conclusion': 'success'}] if state['authorized'] else []
        else:
            runs = [] if params['status'] == 'in_progress' else [{'head_sha': SHA, 'conclusion': 'success'}]
        return SimpleNamespace(status_code=200, json=lambda: {'workflow_runs': runs})
    monkeypatch.setattr(app.http_requests, 'get', get)
    return state, kv


def test_monitor_change_and_recovery(client, monitor, app_module):
    state, kv = monitor
    assert client.get('/tread-monitor').json()['ok'] is True
    kv.pop(app_module._KV_MONITOR_CACHE)
    state['hashes'] = {'tread_check.py': 'modified'}
    result = client.get('/tread-monitor').json()
    assert result['ok'] is False
    assert result['changed'] == ['tread_check.py']
    kv.pop(app_module._KV_MONITOR_CACHE)
    state['hashes'] = {'tread_check.py': 'original'}
    assert client.get('/tread-monitor').json()['ok'] is True


@pytest.mark.parametrize('authorized', [True, False])
def test_deploy_requires_review_for_exact_sha(client, monitor, authorized):
    state, _ = monitor
    state.update(authorized=authorized, vercel=(True, 'b'*40, SHA, True, [], False))
    result = client.get('/tread-monitor').json()
    assert result['unauthorized_deploy'] is (not authorized)


@pytest.mark.parametrize('sha,source_ok', [(None, True), (SHA, False)])
def test_unknown_deploy_source_is_danger(client, monitor, sha, source_ok):
    state, _ = monitor
    state['vercel'] = (True, 'b'*40, sha, source_ok, ['unexpected source'], False)
    assert client.get('/tread-monitor').json()['unauthorized_deploy'] is True


def test_api_failure_is_explicit(client, monitor):
    state, _ = monitor
    state.update(api_error=True, hashes=None)
    result = client.get('/tread-monitor').json()
    assert result['ok'] is None
    assert result['error'] == 'github_unreachable'
    assert result['github_actions_error'] is True


def test_actions_http_error_is_unknown(client, monitor, app_module, monkeypatch):
    monkeypatch.setattr(app_module.http_requests, 'get',
                        lambda *a, **k: SimpleNamespace(status_code=403))
    assert client.get('/tread-monitor').json()['github_actions_error'] is True


@pytest.mark.parametrize("cached", [False, True])
@pytest.mark.parametrize("live_commit", [SHA, "b" * 40])
def test_incoming_signal_ends_at_matching_live_commit(client, monitor, app_module, cached, live_commit):
    state, kv = monitor
    state["vercel"] = (False, live_commit, None, True, [], False)
    if cached:
        client.get("/tread-monitor")
    kv[app_module._KV_DEPLOY_INCOMING] = {"sha": SHA}
    kv[f"{app_module._KV_PRE_DEPLOY_PREFIX}{SHA}"] = {"sha": SHA}
    result = client.get("/tread-monitor").json()
    assert result["deploy_incoming"] is (live_commit != SHA)
    assert result["deploy_incoming_sha"] == (SHA if live_commit != SHA else None)
    assert result["pre_deploy_active"] is False


def test_dispatch_error_is_visible(client, app_module, monkeypatch):
    monkeypatch.setenv('CRON_SECRET', 'test')
    monkeypatch.setenv('GITHUB_DISPATCH_TOKEN', 'test')
    monkeypatch.setenv('VERCEL_ENV', 'production')
    monkeypatch.setattr(app_module, '_kv_get', lambda key: None)
    monkeypatch.setattr(app_module.http_requests, 'post', lambda *a, **k: SimpleNamespace(status_code=403))
    response = client.get('/tread-cron', headers={'Authorization': 'Bearer test'})
    assert response.status_code == 502
    assert response.json() == {'dispatched': False, 'github_status': 403}


def test_public_retry_requires_opt_in(app_module, monkeypatch):
    monkeypatch.delenv('TREAD_PUBLIC_TREE_FALLBACK', raising=False)
    calls = []

    def denied(url, **kwargs):
        calls.append(url)
        return SimpleNamespace(status_code=403)

    monkeypatch.setattr(app_module.http_requests, 'get', denied)
    assert app_module._fetch_monitor_hashes('test') is None
    assert len(calls) == 1


@pytest.mark.parametrize('resource', ['version', 'tread-monitor'])
def test_staging_relays_production_signal(client, app_module, monkeypatch, resource):
    payload = {'ok': False, 'sys_env_mismatches': {'VERCEL_ENV': {'actual': 'preview'}}}
    def get(url, **kwargs):
        assert url == f'https://leima.io/{resource}'
        assert kwargs['allow_redirects'] is False
        return SimpleNamespace(status_code=200, json=lambda: payload)
    monkeypatch.setattr(app_module.http_requests, 'get', get)
    path = f'/_staging/tread/{resource}'
    assert client.get(path, headers={'Host': 'staging.leima.io'}).json() == payload
    assert client.get(path, headers={'Host': 'leima.io'}).status_code == 404

from datetime import datetime, timezone
import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.browser


@pytest.fixture
def status(page, app_module, monkeypatch):
    monkeypatch.setitem(app_module.templates.env.globals, 'tread_modal_enabled', True)
    state = {'tread': {'ok': True, 'cron_fresh': True, 'deployment_ok': True,
                       'review_ok': True, 'disabled_workflows': [], 'vercel_deploying': False,
                       'expected_commit': 'a'*40, 'vercel_deployed_commit': 'a'*40, 'checked_at': '2026-09-20 10:00:00 UTC'},
             'monitor': {'ok': True, 'live_commit': 'a'*40, 'deploying': False, 'github_actions_error': False, 'vercel_api_error': False, 'hashes': {'tread_check.py': 'original'}}}
    page.clock.install(time=datetime(2026, 9, 20, 10, 1, tzinfo=timezone.utc))
    page.route('**/version?*', lambda route: route.fulfill(json={'tread': state['tread']}))
    page.route('**/tread-monitor?*', lambda route: route.fulfill(json=state['monitor']))
    return state


def refresh(page):
    # Trigger the application's existing foreground refresh, without real waits.
    page.evaluate("document.dispatchEvent(new Event('visibilitychange'))")


def test_normal_mismatch_recovery(page, live_url, status):
    page.goto(live_url + '/app')
    expect(page.locator('#tread-text')).to_contain_text('deploy matches git')
    status['tread'].update(ok=False, deployment_ok=False, vercel_deployed_commit='b'*40)
    status['monitor'] = {'ok': None}
    refresh(page)
    expect(page.locator('#tread-text')).to_contain_text('Danger')
    expect(page.locator('#tread-modal-overlay')).to_be_visible()
    page.locator('#tread-modal-close').click()
    status['tread'].update(ok=True, deployment_ok=True, vercel_deployed_commit='a'*40)
    status['monitor'] = {'ok': True, 'hashes': {'tread_check.py': 'original'},
                         'live_commit': 'a'*40, 'deploying': False, 'github_actions_error': False, 'vercel_api_error': False}
    refresh(page)
    expect(page.locator('#tread-modal-overlay')).to_be_visible()
    page.locator('#tread-modal-how').click()
    page.locator('#tread-modal-accept').click()
    refresh(page)
    expect(page.locator('#tread-text')).to_contain_text('deploy matches git')


def test_acceptance_does_not_hide_new_mismatch(page, live_url, status):
    status['tread'].update(ok=False, deployment_ok=False, vercel_deployed_commit='b'*40)
    status['monitor'] = {'ok': None}
    page.goto(live_url + '/app')
    expect(page.locator('#tread-modal-overlay')).to_be_visible()
    page.locator('#tread-modal-how').click()
    page.locator('#tread-modal-accept').click()
    status['tread']['checked_at'] = '2026-09-20 10:01:00 UTC'
    refresh(page)
    expect(page.locator('#tread-modal-overlay')).to_be_visible()


@pytest.mark.parametrize('monitor,message', [
    ({'ok': None}, 'monitor verification unavailable'),
    ({'ok': True, 'deploy_incoming': True}, 'deploy incoming'),
    ({'ok': True, 'unauthorized_deploy': True}, 'unauthorized deploy'),
    ({'ok': True, 'vercel_api_error': True}, 'Vercel API unavailable'),
    ({'ok': True, 'github_actions_error': True}, 'GitHub Actions API unavailable'),
    ({'ok': True, 'deploying': True}, 'Deploying'),
    ({'ok': True, 'deploy_incoming': True, 'review_in_progress': True}, 'code review in progress'),
])
def test_status_is_explained(page, live_url, status, monitor, message):
    status['monitor'] = monitor
    page.goto(live_url + '/app')
    expect(page.locator('#tread-text')).to_contain_text(message)


def test_changed_monitor_file_survives_reload(page, live_url, status):
    page.goto(live_url + '/app')
    expect(page.locator('#tread-text')).to_contain_text('deploy matches git')
    status['monitor']['hashes']['tread_check.py'] = 'changed'
    refresh(page)
    expect(page.locator('#tread-modal-body')).to_contain_text('tread_check.py')
    page.reload()
    expect(page.locator('#tread-text')).to_contain_text('github files changed')


def test_network_failure_is_not_green(page, live_url, status):
    page.route('**/version?*', lambda route: route.abort())
    page.goto(live_url + '/app')
    expect(page.locator('#tread-text')).to_contain_text('/version unreachable')


@pytest.mark.parametrize('path', ['/app', '/validate'])
@pytest.mark.parametrize('checked_at', ['2026-09-20 09:00:00 UTC', None, 'invalid'])
def test_old_or_missing_timestamp_cannot_be_green(page, live_url, status, path, checked_at):
    status['tread']['checked_at'] = checked_at
    page.goto(live_url + path)
    expect(page.locator('#tread-text')).to_contain_text('verification stale or timestamp unavailable')


def test_fresh_status_becomes_stale_without_updated_check(page, live_url, status):
    page.goto(live_url + '/app')
    expect(page.locator('#tread-text')).to_contain_text('deploy matches git')
    page.clock.fast_forward(11 * 60 * 1000)
    expect(page.locator('#tread-text')).to_contain_text('verification stale or timestamp unavailable')


def test_gap_is_not_mismatch_and_survives_recovery(page, live_url, status):
    status['tread'].update(ok=False, cron_fresh=False)
    page.goto(live_url + '/app')
    expect(page.locator('#tread-text')).to_contain_text('monitoring interrupted')
    expect(page.locator('#tread-text')).not_to_contain_text('mismatch')
    status['tread'].update(ok=True, cron_fresh=True)
    page.reload()
    expect(page.locator('#tread-text')).to_contain_text('monitoring interrupted')


def test_replacement_server_cannot_clear_incoming_signal(page, live_url, status):
    status['monitor'].update(deploy_incoming=True, deploy_incoming_sha='b'*40)
    page.goto(live_url + '/app')
    expect(page.locator('#tread-text')).to_contain_text('deploy incoming')
    status['monitor'].update(deploy_incoming=False, live_commit='b'*40)
    status['tread'].update(expected_commit='b'*40, vercel_deployed_commit='b'*40)
    refresh(page)
    expect(page.locator('#tread-text')).to_contain_text('deployment observed')
    expect(page.locator('#tread-text')).not_to_contain_text('deploy incoming')
    page.reload()
    expect(page.locator('#tread-modal-overlay')).to_be_visible()
    page.locator('#tread-modal-close').click()
    expect(page.locator('#tread-text')).to_contain_text('deployment observed')
    refresh(page)
    page.locator('#tread-modal-accept').click()
    expect(page.locator('#tread-text')).to_contain_text('deploy matches git')


def test_userscript_baseline_requires_menu_acceptance(page):
    from pathlib import Path

    source = (Path(__file__).resolve().parents[2] / 'tread.user.js').read_text(encoding='utf8')
    page.evaluate('''() => {
        window.store = {};
        window.GM_getValue = (k, fallback) => store[k] ?? fallback;
        window.GM_setValue = (k, v) => { store[k] = v; };
        window.GM_registerMenuCommand = (_, fn) => { window.accept = fn; };
        window.GM_xmlhttpRequest = () => {};
    }''')
    page.add_script_tag(content=source)
    assert page.evaluate("checkFileHashes({file:'old'})") == []
    for _ in range(2):
        assert page.evaluate("checkFileHashes({file:'new'})") == ['file']
    page.evaluate('window.accept()')
    assert page.evaluate("checkFileHashes({file:'new'})") == []


def test_version_failure_does_not_hide_deploy(page, live_url, status):
    status['monitor']['deploy_incoming'] = True
    page.route('**/version?*', lambda route: route.abort())
    page.goto(live_url + '/app')
    expect(page.locator('#tread-text')).to_contain_text('deploy incoming')
    expect(page.locator('#tread-text')).to_contain_text('/version unreachable')


def test_preview_claim_cannot_turn_production_green(page, live_url, status):
    status['monitor']['sys_env_mismatches'] = {'VERCEL_ENV': {'actual': 'preview'}}
    page.goto(live_url + '/app')
    expect(page.locator('#tread-text')).to_contain_text('preview reported')
    expect(page.locator('#tread-text')).not_to_contain_text('deploy matches git')


@pytest.mark.parametrize('width,height', [(375, 560), (1024, 600)])
def test_visible_acceptance_only_covers_verified_files(page, live_url, status, width, height):
    page.set_viewport_size({'width': width, 'height': height})
    status['monitor'].update(ok=False, changed=['tread_check.py'])
    page.goto(live_url + '/app')
    accept = page.locator('#tread-modal-accept')
    expect(accept).to_be_in_viewport(ratio=1)
    expect(page.locator('#tread-modal-verify')).to_be_hidden()
    accept.click()
    expect(page.locator('#tread-text')).to_contain_text('deploy matches git')
    # An older tab can refresh the shared baseline without recording approval.
    page.evaluate('''() => localStorage.setItem('leima_git_tree_v4',
        JSON.stringify({ts: Date.now(), hashes: {'tread_check.py': 'original'}}))''')
    page.reload()
    expect(page.locator('#tread-text')).to_contain_text('deploy matches git')
    status['monitor']['hashes']['tread_check.py'] = 'another version'
    refresh(page)
    expect(page.locator('#tread-modal-body')).to_contain_text('tread_check.py')
    expect(accept).to_be_visible()


def test_older_sample_is_explained_when_live_commit_changes(page, live_url, status):
    status['monitor']['live_commit'] = 'b' * 40
    page.goto(live_url + '/app')
    expect(page.locator('#tread-text')).to_contain_text('waiting for a verification sample for the live release')
    expect(page.locator('#tread-text')).not_to_contain_text('deploy matches git')


def test_staging_preview_still_warns_about_monitor_files(page, live_url, status):
    page.route('https://staging.leima.io/app', lambda route: route.fulfill(
        response=page.request.get(live_url + '/app')))
    status['monitor']['sys_env_mismatches'] = {
        'VERCEL_ENV': {'actual': 'preview'},
        'VERCEL_GIT_COMMIT_REF': {'actual': 'staging'},
    }
    page.goto('https://staging.leima.io/app')
    expect(page.locator('#tread-text')).to_contain_text('staging preview')
    expect(page.locator('#tread-text')).not_to_contain_text('Danger')
    status['monitor'].update(ok=False, changed=['tread_check.py'])
    refresh(page)
    expect(page.locator('#tread-text')).to_contain_text('github files changed')
    expect(page.locator('#tread-modal-overlay')).to_be_visible()

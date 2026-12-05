import hashlib
import json
import subprocess

import pytest

from research import evidence_store as es


@pytest.fixture
def archive(tmp_path):
    root = tmp_path / 'private'
    root.mkdir()
    subprocess.run(['git', 'init', str(root)], check=True, capture_output=True)
    subprocess.run(['git', '-C', str(root), 'remote', 'add', 'origin',
                    'https://github.com/' + es.DEFAULT_REPO], check=True)
    return root


def metadata():
    return dict(id='E-beetle-v1', research_id='bombardier-beetle', source_id='S10',
                title='Private title', url='https://example.org/source?token=private',
                retrieved_at='2026-10-07T12:00:00+03:00', collected_by='Private actor',
                access='restricted', access_note='Private access note')


def intake(archive, tmp_path):
    source = tmp_path / 'input.pdf'
    source.write_bytes(b'%PDF-test-source')
    return es.add(archive, source, metadata())


def test_round_trip_and_public_export_excludes_private_data(archive, tmp_path):
    item = intake(archive, tmp_path)
    assert item['sha256'] == hashlib.sha256(b'%PDF-test-source').hexdigest()
    target = tmp_path / 'copy.pdf'
    es.retrieve(archive, item['id'], item['sha256'], target)
    assert target.read_bytes() == b'%PDF-test-source'
    out = tmp_path / 'reference.json'
    public = es.export_reference(archive, item['id'], item['sha256'], out)
    assert set(public) == {'id', 'research_id', 'source_id', 'sha256', 'size',
                           'schema_version', 'delivery', 'verification'}
    text = out.read_text()
    for secret in ('private', 'Private', 'token', es.DEFAULT_REPO):
        assert secret not in text
    assert public['verification']['original_source'] == 'not_checked'


def test_tampering_blocks_retrieval_and_export(archive, tmp_path):
    item = intake(archive, tmp_path)
    (archive / item['object_path']).write_bytes(b'tampered')
    with pytest.raises(ValueError):
        es.retrieve(archive, item['id'], item['sha256'], tmp_path / 'out')
    with pytest.raises(ValueError):
        es.export_reference(archive, item['id'], item['sha256'], tmp_path / 'ref')
    assert not (tmp_path / 'out').exists()
    assert not (tmp_path / 'ref').exists()


def test_wrong_expected_hash_and_record_path_rejected(archive, tmp_path):
    item = intake(archive, tmp_path)
    with pytest.raises(ValueError):
        es.verify(archive, item['id'], '0' * 64)
    path = archive / 'records' / (item['id'] + '.json')
    item['object_path'] = '../../input.pdf'
    path.write_text(json.dumps(item))
    with pytest.raises(ValueError):
        es.verify(archive, item['id'], item['sha256'])


@pytest.mark.parametrize('bad_id', ['../escape', '/absolute', 'x/y', '', 'a.b'])
def test_record_traversal_rejected(archive, tmp_path, bad_id):
    source = tmp_path / 'source'
    source.write_bytes(b'data')
    data = metadata() | {'id': bad_id}
    with pytest.raises(ValueError):
        es.add(archive, source, data)


def test_no_overwrites_and_no_duplicate_id(archive, tmp_path):
    item = intake(archive, tmp_path)
    with pytest.raises(ValueError):
        es.add(archive, tmp_path / 'input.pdf', metadata())
    target = tmp_path / 'existing'
    target.write_bytes(b'keep')
    with pytest.raises(FileExistsError):
        es.retrieve(archive, item['id'], item['sha256'], target)
    assert target.read_bytes() == b'keep'


def test_unknown_retrieval_time_kept_separate_from_recording_time(archive, tmp_path):
    source = tmp_path / 'old-source'
    source.write_bytes(b'old source')
    item = es.add(archive, source, metadata() | {
        'retrieved_at': None, 'retrieval_note': 'Only a historical date is known.'})
    assert item['retrieved_at'] is None
    assert item['recorded_at']
    with pytest.raises(ValueError):
        es.add(archive, source, metadata() | {'id': 'E-other', 'retrieved_at': None})


def test_multiple_records_share_content_without_overwriting(archive, tmp_path):
    first = intake(archive, tmp_path)
    second = es.add(archive, tmp_path / 'input.pdf', metadata() | {'id': 'E-second'})
    assert first['sha256'] == second['sha256']
    assert len(list((archive / 'objects').iterdir())) == 1


def test_naive_timestamp_and_oversize_rejected(archive, tmp_path, monkeypatch):
    source = tmp_path / 'data'
    source.write_bytes(b'12345')
    with pytest.raises(ValueError):
        es.add(archive, source, metadata() | {'retrieved_at': '2026-12-05'})
    monkeypatch.setattr(es, 'MAX_BYTES', 4)
    with pytest.raises(ValueError):
        es.add(archive, source, metadata())


def test_public_repo_publication_fails_before_git_mutation(archive, monkeypatch):
    calls = []
    real_run = es.run
    def fake_run(*args, **kwargs):
        calls.append(args)
        if args[:3] == ('gh', 'repo', 'view'):
            return json.dumps({'nameWithOwner': es.DEFAULT_REPO, 'isPrivate': False})
        return real_run(*args, **kwargs)
    monkeypatch.setattr(es, 'run', fake_run)
    with pytest.raises(ValueError):
        es.publish(archive)
    assert not any(c[:2] in [('git', 'add'), ('git', 'commit'), ('git', 'push')] for c in calls)


def test_wrong_remote_rejected(archive, tmp_path):
    subprocess.run(['git', '-C', str(archive), 'remote', 'set-url', 'origin',
                    'https://github.com/fxg55647/leima'], check=True)
    with pytest.raises(ValueError):
        intake(archive, tmp_path)

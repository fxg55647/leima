"""Private research source archive. No downloading, extraction or AI calls.

Run with python -m research.evidence_store --help.
Only clone/publish contact GitHub; local operations never publish anything.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import urlsplit

DEFAULT_REPO = 'fxg55647/leima-research-evidence'
DEFAULT_STORE = Path('evidence/research-repository')
MAX_BYTES = 40 * 1024 * 1024


def run(*args, cwd=None):
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True,
                          text=True, encoding='utf-8').stdout.strip()


def identifier(value):
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z][A-Za-z0-9_-]{0,100}', value):
        raise ValueError('Invalid identifier')
    return value


def repository(value):
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', value):
        raise ValueError('Expected owner/repository')
    return value


def sha256(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def write_new(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


def check_private(repo):
    repository(repo)
    info = json.loads(run('gh', 'repo', 'view', repo, '--json', 'nameWithOwner,isPrivate'))
    if info.get('isPrivate') is not True or info.get('nameWithOwner', '').lower() != repo.lower():
        raise ValueError('GitHub target is not the expected private repository')


def check_store(store, repo):
    """Reject the public checkout, nested paths and links out of the archive."""
    store = Path(store).resolve()
    repository(repo)
    if not (store / '.git').is_dir():
        raise ValueError('Store must be a separate Git clone')
    top = Path(run('git', 'rev-parse', '--show-toplevel', cwd=store)).resolve()
    if top != store:
        raise ValueError('Store must be the repository root')
    remote = run('git', 'remote', 'get-url', 'origin', cwd=store)
    if remote not in (f'https://github.com/{repo}', f'https://github.com/{repo}.git',
                      f'git@github.com:{repo}.git'):
        raise ValueError('Store origin does not match the evidence repository')
    for folder in ('objects', 'records'):
        target = store / folder
        if target.is_symlink() or (target.exists() and target.resolve().parent != store):
            raise ValueError('Archive folders must not redirect outside the store')
    return store


def clone(store, repo):
    check_private(repo)
    store = Path(store).absolute()
    if store.exists():
        raise ValueError('Clone destination already exists')
    store.parent.mkdir(parents=True, exist_ok=True)
    run('gh', 'repo', 'clone', repo, str(store))
    # All archive publication uses staging, separate from the public app deploy.
    remote_branches = run('git', 'branch', '-r', cwd=store).splitlines()
    if any(b.strip() == 'origin/staging' for b in remote_branches):
        run('git', 'switch', '--track', 'origin/staging', cwd=store)
    else:
        run('git', 'switch', '-c', 'staging', cwd=store)
    check_store(store, repo)


def record_path(store, ident):
    path = store / 'records' / (identifier(ident) + '.json')
    if path.is_symlink():
        raise ValueError('Record must not be a symlink')
    return path


def add(store, source, metadata, repo=DEFAULT_REPO):
    store = check_store(store, repo)
    ident = identifier(metadata.get('id'))
    identifier(metadata.get('research_id'))
    identifier(metadata.get('source_id'))
    for key in ('title', 'collected_by', 'access_note'):
        if not isinstance(metadata.get(key), str) or not metadata[key].strip():
            raise ValueError(f'Missing {key}')
    if metadata.get('access') not in ('public', 'restricted', 'unknown'):
        raise ValueError('Invalid source access')
    url = urlsplit(metadata.get('url', ''))
    if url.scheme != 'https' or not url.netloc or url.username or url.password:
        raise ValueError('Source requires an HTTPS URL without credentials')
    if metadata.get('retrieved_at') is None:
        if not isinstance(metadata.get('retrieval_note'), str) or not metadata['retrieval_note'].strip():
            raise ValueError('Unknown retrieval time requires retrieval_note')
    else:
        timestamp = datetime.fromisoformat(metadata['retrieved_at'])
        if timestamp.utcoffset() is None:
            raise ValueError('retrieved_at must include a timezone')
    target_record = record_path(store, ident)
    if target_record.exists():
        raise ValueError('Record ID already exists; use a new version ID')
    source = Path(source)
    if not source.is_file() or source.is_symlink() or source.stat().st_size > MAX_BYTES:
        raise ValueError('Source must be a regular file of at most 40 MiB')
    content_hash = sha256(source)
    objects = store / 'objects'
    objects.mkdir(exist_ok=True)
    dest = objects / content_hash
    if dest.is_symlink():
        raise ValueError('Object must not be a symlink')
    try:
        with dest.open('xb') as output, source.open('rb') as incoming:
            # Bounded read also handles a file that grows during intake.
            remaining = MAX_BYTES + 1
            while remaining:
                chunk = incoming.read(min(1024 * 1024, remaining))
                if not chunk:
                    break
                output.write(chunk)
                remaining -= len(chunk)
    except FileExistsError:
        pass
    if dest.stat().st_size > MAX_BYTES or sha256(dest) != content_hash:
        raise ValueError('Source changed during intake or stored object is corrupt')
    # Whitelist fields: arbitrary input keys are not silently persisted.
    item = {key: metadata[key] for key in (
        'id', 'research_id', 'source_id', 'title', 'url', 'retrieved_at',
        'collected_by', 'access', 'access_note')}
    if metadata.get('retrieval_note'):
        item['retrieval_note'] = metadata['retrieval_note']
    item.update(schema_version=1, recorded_at=datetime.now(timezone.utc).isoformat(),
                sha256=content_hash, size=dest.stat().st_size,
                object_path='objects/' + content_hash,
                verification={'file_integrity': 'recorded',
                              'package_integrity': 'not_checked',
                              'original_source': 'not_checked'})
    write_new(target_record, item)
    return item


def verify(store, ident, expected_sha256, repo=DEFAULT_REPO):
    store = check_store(store, repo)
    if not re.fullmatch(r'[0-9a-f]{64}', expected_sha256):
        raise ValueError('Expected SHA-256 must come from the research reference')
    item = json.loads(record_path(store, ident).read_text(encoding='utf-8'))
    if item.get('id') != ident or item.get('sha256') != expected_sha256:
        raise ValueError('Record does not match the expected reference')
    if item.get('object_path') != 'objects/' + expected_sha256:
        raise ValueError('Invalid object path')
    target = store / 'objects' / expected_sha256
    if target.is_symlink() or not target.is_file() or target.stat().st_size != item.get('size'):
        raise ValueError('Invalid or missing stored object')
    if sha256(target) != expected_sha256:
        raise ValueError('Stored object SHA-256 mismatch')
    return item, target


def retrieve(store, ident, expected_sha256, destination, repo=DEFAULT_REPO):
    item, source = verify(store, ident, expected_sha256, repo)
    destination = Path(destination)
    # Never overwrite an existing working file.
    with destination.open('xb') as output, source.open('rb') as incoming:
        shutil.copyfileobj(incoming, output)
    if sha256(destination) != expected_sha256:
        raise ValueError('Retrieved copy SHA-256 mismatch')
    return item


def export_reference(store, ident, expected_sha256, destination, repo=DEFAULT_REPO):
    item, _ = verify(store, ident, expected_sha256, repo)
    public = {key: item[key] for key in ('id', 'research_id', 'source_id', 'sha256', 'size')}
    public.update(schema_version=1, delivery='on_request',
                  verification={'file_integrity': 'checked_at_export',
                                'package_integrity': 'not_checked',
                                'original_source': 'not_checked'})
    # Private URL, title, notes, actor, paths and repo name never leave the archive.
    write_new(Path(destination), public)
    return public


def publish(store, repo=DEFAULT_REPO):
    store = check_store(store, repo)
    check_private(repo)  # Fail closed before staging, committing or uploading.
    if run('git', 'branch', '--show-current', cwd=store) != 'staging':
        raise ValueError('Publication requires the staging branch')
    if run('git', 'diff', '--cached', '--name-only', cwd=store):
        raise ValueError('Pre-existing staged changes; review them separately')
    selected = []
    for path in sorted((store / 'records').glob('*.json')):
        record = json.loads(path.read_text(encoding='utf-8'))
        _, obj = verify(store, path.stem, record['sha256'], repo)
        selected.extend([path.relative_to(store).as_posix(), obj.relative_to(store).as_posix()])
    if not selected:
        raise ValueError('No verified records to publish')
    run('git', 'add', '--', *sorted(set(selected)), cwd=store)
    if run('git', 'diff', '--cached', '--name-only', cwd=store):
        run('git', 'commit', '-m', 'Archive research source records and content hashes', cwd=store)
    run('git', 'push', 'origin', 'staging', cwd=store)
    return run('git', 'rev-parse', 'HEAD', cwd=store)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--store', type=Path, default=DEFAULT_STORE)
    parser.add_argument('--repo', default=DEFAULT_REPO)
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('clone')
    commands.add_parser('publish')
    intake = commands.add_parser('add')
    intake.add_argument('file', type=Path)
    intake.add_argument('--metadata', type=Path, required=True)
    for name in ('verify', 'get', 'export-reference'):
        cmd = commands.add_parser(name)
        cmd.add_argument('id')
        cmd.add_argument('--sha256', required=True)
        if name != 'verify':
            cmd.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == 'clone':
            clone(args.store, args.repo)
            result = {'status': 'cloned_private_repository'}
        elif args.command == 'add':
            item = add(args.store, args.file, json.loads(args.metadata.read_text(encoding='utf-8')), args.repo)
            result = {'id': item['id'], 'sha256': item['sha256'], 'status': 'stored_locally'}
        elif args.command == 'publish':
            result = {'status': 'pushed_private_staging', 'commit': publish(args.store, args.repo)}
        elif args.command == 'export-reference':
            result = export_reference(args.store, args.id, args.sha256, args.out, args.repo)
        else:
            if args.command == 'get':
                retrieve(args.store, args.id, args.sha256, args.out, args.repo)
            else:
                verify(args.store, args.id, args.sha256, args.repo)
            result = {'id': args.id, 'status': 'file_hash_verified',
                      'package_integrity': 'not_checked', 'original_source': 'not_checked'}
        print(json.dumps(result, ensure_ascii=False))
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        # Do not echo gh output, private metadata or potentially signed URLs.
        parser.exit(1, f'Evidence operation failed ({type(error).__name__}). Check inputs, permissions and repository state.\n')


if __name__ == '__main__':
    main()

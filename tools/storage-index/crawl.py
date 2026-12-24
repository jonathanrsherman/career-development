"""Crawl storage sources live and refresh their rows in storage.sqlite.

  python3 crawl.py                   # every source that is reachable
  python3 crawl.py icloud github     # only these sources
  python3 crawl.py --list            # show which sources are reachable

Each crawled source replaces only its own rows; sources that are skipped keep
their previous rows. Names, paths, sizes and dates only; no file contents are
read, and iCloud/OneDrive placeholders are not downloaded.

Dropbox and Google Drive are read from the desktop app's folder under
~/Library/CloudStorage when present, otherwise through rclone remotes named
'dropbox' and 'gdrive' (override with --dropbox-remote / --gdrive-remote).
GitHub uses the logged-in gh CLI.
"""
import argparse
import datetime
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys

HERE = Path(__file__).resolve().parent
HOME = Path.home()
CLOUD = HOME / 'Library' / 'CloudStorage'
SOURCES = ['icloud', 'onedrive', 'dropbox', 'gdrive', 'gdrive_shared', 'local', 'github']
LOCAL_SKIP = {'Library', 'Applications', 'aws-cli', 'node_modules', '.git', '__pycache__'}


def iso(ts):
    return datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def walk(root, label, skip=frozenset()):
    """Yield (type, path, size, modified, mime, url) for everything under root."""
    stack = [(Path(root), label)]
    while stack:
        directory, shown = stack.pop()
        try:
            entries = list(os.scandir(directory))
        except OSError as e:
            print(f'  ! cannot read {directory}: {e.strerror}', file=sys.stderr)
            continue
        for e in entries:
            if e.name.startswith('.') or e.name in skip or e.is_symlink():
                continue
            path = f'{shown}/{e.name}'
            try:
                st = e.stat(follow_symlinks=False)
            except OSError:
                continue
            if e.is_dir(follow_symlinks=False):
                yield 'folder', path, None, iso(st.st_mtime), None, None
                if not e.name.endswith(('.app', '.photoslibrary')):
                    stack.append((Path(e.path), path))
            else:
                yield 'file', path, st.st_size, iso(st.st_mtime), None, None


def cloud_dir(prefix):
    return sorted(CLOUD.glob(prefix + '*')) if CLOUD.exists() else []


def rclone(remote, label, extra=()):
    cmd = ['rclone', 'lsjson', '-R', '--fast-list', *extra, f'{remote}:']
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, text=True)
    # lsjson prints one object per line, so stream instead of loading it all.
    for line in proc.stdout:
        line = line.strip().rstrip(',')
        if not line.startswith('{'):
            continue
        r = json.loads(line)
        is_dir = r.get('IsDir')
        url = None
        if r.get('ID') and label.startswith('/My Drive'):
            kind = 'drive/folders' if is_dir else 'file/d'
            url = f'https://drive.google.com/{kind}/{r["ID"]}'
        yield ('folder' if is_dir else 'file', f'{label}/{r["Path"]}',
               None if is_dir else r.get('Size'), r.get('ModTime'), r.get('MimeType'), url)
    if proc.wait():
        raise RuntimeError(f'rclone exited with {proc.returncode}')


def has_remote(name):
    if not shutil.which('rclone'):
        return False
    out = subprocess.run(['rclone', 'listremotes'], capture_output=True, text=True).stdout
    return f'{name}:' in out.split()


def gh(*args):
    out = subprocess.run(['gh', 'api', *args], capture_output=True, text=True)
    return json.loads(out.stdout) if out.returncode == 0 else None


def github():
    pages = gh('user/repos?per_page=100&affiliation=owner,collaborator,organization_member', '--paginate', '--slurp')
    for repo in (r for page in pages for r in page):
        full, branch = repo['full_name'], repo.get('default_branch')
        tree = gh(f'repos/{full}/git/trees/{branch}?recursive=1') if branch else None
        if not tree or 'tree' not in tree:
            print(f'  ! {full}: empty or unreadable', file=sys.stderr)
            continue
        if tree.get('truncated'):
            print(f'  ! {full}: tree truncated by GitHub API', file=sys.stderr)
        base = f'/GitHub/{full}'
        yield 'folder', base, None, repo.get('pushed_at'), None, repo['html_url']
        for t in tree['tree']:
            is_dir = t['type'] == 'tree'
            url = f'{repo["html_url"]}/{"tree" if is_dir else "blob"}/{branch}/{t["path"]}'
            yield 'folder' if is_dir else 'file', f'{base}/{t["path"]}', t.get('size'), None, None, url


def plan(a):
    """Return {source: (description, generator factory)} for reachable sources."""
    found = {}
    icloud = HOME / 'Library' / 'Mobile Documents' / 'com~apple~CloudDocs'
    if icloud.exists():
        found['icloud'] = (str(icloud), lambda: walk(icloud, '/iCloud Drive'))
    for d in cloud_dir('OneDrive'):
        found['onedrive'] = (str(d), lambda d=d: walk(d, '/OneDrive'))
    for d in cloud_dir('Dropbox'):
        found['dropbox'] = (str(d), lambda d=d: walk(d, ''))
    if 'dropbox' not in found and has_remote(a.dropbox_remote):
        found['dropbox'] = (f'rclone {a.dropbox_remote}:', lambda: rclone(a.dropbox_remote, '', ['--no-mimetype']))
    for d in cloud_dir('GoogleDrive'):
        for sub, src in (('My Drive', 'gdrive'), ('Shared drives', 'gdrive_shared')):
            if (d / sub).exists():
                found[src] = (str(d / sub), lambda d=d, sub=sub: walk(d / sub, '/' + sub))
    if 'gdrive' not in found and has_remote(a.gdrive_remote):
        r = a.gdrive_remote
        found['gdrive'] = (f'rclone {r}:', lambda: rclone(r, '/My Drive'))
        found['gdrive_shared'] = (f'rclone {r}: (shared with me)',
                                  lambda: rclone(r, '/My Drive', ['--drive-shared-with-me']))
    found['local'] = (str(HOME), lambda: walk(HOME, '~', LOCAL_SKIP))
    if shutil.which('gh') and subprocess.run(['gh', 'auth', 'status'], capture_output=True).returncode == 0:
        found['github'] = ('gh CLI', github)
    return found


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('sources', nargs='*', metavar='source', help=' '.join(SOURCES))
    p.add_argument('--list', action='store_true', help='Show reachable sources and exit')
    p.add_argument('--dropbox-remote', default='dropbox')
    p.add_argument('--gdrive-remote', default='gdrive')
    a = p.parse_args()
    if bad := set(a.sources) - set(SOURCES):
        p.error(f'unknown source(s): {", ".join(sorted(bad))}')
    found = plan(a)
    wanted = a.sources or SOURCES
    if a.list:
        for s in SOURCES:
            print(f'{s:14} {found[s][0] if s in found else "not reachable (kept from previous index)"}')
        return

    db = sqlite3.connect(HERE / 'storage.sqlite')
    coverage_path = HERE / 'coverage.json'
    coverage = json.loads(coverage_path.read_text()) if coverage_path.exists() else {'sources': {}}
    for source in wanted:
        if source not in found:
            print(f'- {source}: not reachable, keeping previous rows')
            continue
        where, rows = found[source]
        print(f'- {source}: crawling {where}', flush=True)
        counts = {'file': 0, 'folder': 0}
        started = datetime.datetime.now(datetime.timezone.utc).isoformat()
        try:
            db.execute('DELETE FROM files WHERE source=?', (source,))
            for kind, path, size, modified, mime, url in rows():
                db.execute('INSERT INTO files(source,type,name,path,size_bytes,modified,mime_type,url) '
                           'VALUES(?,?,?,?,?,?,?,?)',
                           (source, kind, path.rsplit('/', 1)[-1], path, size, modified, mime, url))
                counts[kind] += 1
                if sum(counts.values()) % 20000 == 0:
                    print(f'    {sum(counts.values()):,} items...', flush=True)
        except (RuntimeError, KeyboardInterrupt, TypeError) as e:
            db.rollback()
            print(f'  ! {source} failed ({e!r}); previous rows kept', file=sys.stderr)
            continue
        db.commit()
        coverage['sources'][source] = {'counts': counts, 'input': where, 'crawled_at': started}
        print(f'    {counts["file"]:,} files, {counts["folder"]:,} folders')

    print('Rebuilding search index...', flush=True)
    db.execute("INSERT INTO search(search) VALUES('rebuild')")
    db.commit()
    coverage['built_at'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    coverage['total_records'] = db.execute('SELECT count(*) FROM files').fetchone()[0]
    coverage['integrity_check'] = db.execute('PRAGMA integrity_check').fetchone()[0]
    coverage_path.write_text(json.dumps(coverage, indent=2))
    print(f'Done: {coverage["total_records"]:,} records total, integrity {coverage["integrity_check"]}')


if __name__ == '__main__':
    main()

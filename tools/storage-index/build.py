"""Build a metadata search index from the existing Claude Drive Map exports."""
import collections
import datetime
import hashlib
import json
from pathlib import Path
import sqlite3

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent.parent / 'Drive Map 2026-10-10'
db = sqlite3.connect(HERE / 'storage.sqlite')
db.executescript('''
DROP TABLE IF EXISTS search;
DROP TABLE IF EXISTS files;
CREATE TABLE files(id INTEGER PRIMARY KEY, source TEXT, type TEXT, name TEXT,
 path TEXT, size_bytes INTEGER, modified TEXT, mime_type TEXT, url TEXT);
CREATE VIRTUAL TABLE search USING fts5(name, path, content='files', content_rowid='id');
CREATE INDEX source_idx ON files(source, type);
''')
report = {'built_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
          'snapshot': '2026-10-10', 'scope': 'Filename, path and metadata only; no file contents.',
          'sources': {}, 'limitations': (SOURCE / 'README.md').read_text()}
for p in sorted(SOURCE.glob('Inventory_*.tsv')):
    source = p.stem.removeprefix('Inventory_')
    # Original exports contain unescaped line breaks in a few filenames.
    # Only file/folder prefixes start a new record; preserve embedded breaks.
    with p.open(newline='') as f:
        header = f.readline().rstrip('\r\n').split('\t')
        records, current = [], ''
        for line in f:
            if line.startswith(('file\t', 'folder\t')):
                if current:
                    records.append(current)
                current = line
            else:
                current += line
        if current:
            records.append(current)
    counts = collections.Counter()
    for record in records:
        fields = record.rstrip('\r\n').split('\t')
        if len(fields) > len(header):
            raise ValueError(f'Unexpected tabs in {p.name}: {len(fields)} fields')
        r = dict(zip(header, fields))
        path = r['path']
        size = r.get('size_bytes', '')
        db.execute('INSERT INTO files(source,type,name,path,size_bytes,modified,mime_type,url) VALUES(?,?,?,?,?,?,?,?)',
                   (source, r['type'], path.rsplit('/', 1)[-1], path,
                    int(size) if size else None, r.get('modified'), r.get('mimeType'), r.get('url')))
        counts[r['type']] += 1
    report['sources'][source] = {'counts': dict(counts), 'input': str(p),
                                 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}
db.execute("INSERT INTO search(search) VALUES('rebuild')")
db.commit()
report['total_records'] = db.execute('SELECT count(*) FROM files').fetchone()[0]
report['integrity_check'] = db.execute('PRAGMA integrity_check').fetchone()[0]
(HERE / 'coverage.json').write_text(json.dumps(report, indent=2))
print(json.dumps({k: v for k, v in report.items() if k != 'limitations'}, indent=2))

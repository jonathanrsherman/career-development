"""Search the storage snapshot: python3 search.py resume --source icloud."""
import argparse
import json
from pathlib import Path
import sqlite3

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('query', nargs='?', default='')
p.add_argument('--source', choices=['icloud', 'onedrive', 'dropbox', 'gdrive', 'gdrive_shared', 'local', 'github'])
p.add_argument('--limit', type=int, default=30)
p.add_argument('--substring', action='store_true', help='Literal substring search instead of word search')
p.add_argument('--stats', action='store_true')
a = p.parse_args()
db = sqlite3.connect(f'file:{Path(__file__).with_name("storage.sqlite")}?mode=ro', uri=True)
db.row_factory = sqlite3.Row
if a.stats:
    rows = db.execute('SELECT source,type,count(*) AS count FROM files GROUP BY source,type')
else:
    conditions, params = [], []
    sql = 'SELECT f.source,f.type,f.path,f.size_bytes,f.modified,f.url FROM files f'
    if a.query:
        if a.substring:
            conditions.append('instr(lower(f.path),lower(?)) > 0')
            params.append(a.query)
        else:
            sql += ' JOIN search ON search.rowid=f.id'
            conditions.append('search MATCH ?')
            params.append(' AND '.join('"' + word.replace('"', '""') + '"' for word in a.query.split()))
    if a.source:
        conditions.append('f.source=?')
        params.append(a.source)
    if conditions:
        sql += ' WHERE ' + ' AND '.join(conditions)
    sql += ' LIMIT ?'
    params.append(max(1, a.limit))
    rows = db.execute(sql, params)
print(json.dumps([dict(row) for row in rows], ensure_ascii=False, indent=2))

"""Optional local endpoint smoke checks against an already running server."""
import urllib.request,urllib.error,json,csv,io
from pathlib import Path
base='http://127.0.0.1:4174'
checks=[]
def check(path,expected):
    try:
        with urllib.request.urlopen(base+path) as r:status=r.status;body=r.read()
    except urllib.error.HTTPError as e:status=e.code;body=e.read()
    assert status==expected,(path,status,expected)
    checks.append({'path':path,'status':status,'passed':True});return body
report=json.loads(check('/api/report',200))
rows=list(csv.DictReader(io.StringIO(check('/api/export.csv',200).decode())))
assert len(rows)==len(report['cards'])
assert json.loads(rows[0]['filters'])==report['filters']
for p in ['/data/synthetic_adoption.sqlite','/data/kpi_checks.json','/data-v2/workforce_access.csv','/data-v2/synthetic_adoption.sqlite','/../analytics.py','/%2e%2e/analytics.py','/README.md']:check(p,404)
check('/api/report?dataset=OTHER',400);check('/api/report?role=examiner',400);check('/api/report?wave=1&wave=2',400)
check('/assets/fonts/OpenAISans-Regular.woff2',200)
Path('validation/http-checks.json').write_text(json.dumps({'status':'passed','checks':checks},indent=2))
print('HTTP checks passed:',len(checks))

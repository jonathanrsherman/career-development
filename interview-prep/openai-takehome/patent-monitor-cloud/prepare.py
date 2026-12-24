"""Build server-only fixture from the verified original; never publish raw rows as assets."""
import sys,json,gzip,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
ORIGINAL=ROOT.parent/'patent-workflow-adoption-monitor'
sys.path.insert(0,str(ORIGINAL))
from analytics import Monitor
m=Monitor()
used=['org_units','examiners','memberships','licenses','applications','assignments','runs','findings','workflow_events','measurements','opportunities','training','barriers','quality_reviews','incidents','governance_decisions','tool_calls','feedback']
data={k:getattr(m,k) for k in ['manifest','rollout_plan','org_reference','workforce','contract']}
data['tables']={k:m.tables[k] for k in used}
raw=json.dumps(data,separators=(',',':')).encode()
(ROOT/'source/fixture.json.gz').write_bytes(gzip.compress(raw,mtime=0))
(ROOT/'source/fixture.sha256').write_text(hashlib.sha256(raw).hexdigest())
# Every report field is compared, not just headline values.
cases=[{}, {'condition':'baseline'}, {'condition':'workflow'},{'telemetry':'known'},{'telemetry':'missing'},{'role':'supervisor'},{'role':'analyst'}]
for key,vs in [('wave',['1','2','3']),('unit',[o['id'] for o in m.options()['units']]),('experience',m.options()['experience']),('complexity',m.options()['complexity']),('stage',m.options()['stage'])]:
    cases.extend({key:v} for v in vs)
cases.extend([{'start':'2026-08-01','end':'2026-09-15'},{'start':'2026-10-23','end':'2026-10-23'},{'end':'2026-06-26'},{'end':'2026-08-23'},{'unit':m.options()['units'][0]['id'],'wave':'1','stage':'claims'}, {'wave':'2','complexity':m.options()['complexity'][0],'experience':m.options()['experience'][0]}])
(ROOT/'validation').mkdir(exist_ok=True)
(ROOT/'validation/parity.json').write_text(json.dumps([{'raw':c,'report':m.report(c)} for c in cases]))
print('Prepared verified fixture:',len(raw),'bytes; parity cases:',len(cases))

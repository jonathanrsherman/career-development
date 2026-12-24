"""Copy model-safe sources only; create inspectable manifest, frozen snapshot and teaching telemetry."""
from pathlib import Path
import json,csv,hashlib,shutil,zipfile,re
ROOT=Path(__file__).resolve().parent
SRC=ROOT.parent/'uspto-briefing-demo/sources'
def build():
 out=ROOT/'data/briefing-sources'; out.mkdir(exist_ok=True,parents=True)
 files=[]; records=[]
 for p in sorted(SRC.rglob('*')):
  if not p.is_file(): continue
  rel=p.relative_to(SRC); dest=out/rel; dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(p,dest)
  text=p.read_text(); item={'path':str(rel),'text':text,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}; files.append(item)
  if p.suffix=='.csv':
   rows=list(csv.DictReader(text.splitlines()))
   for row in rows:
    if p.name=='issues_and_actions.csv': row={**row,'record_id':row['issue_id'],'source_id':'ISSUES_AND_ACTIONS','source_version':'1'}
    for key in ['opening_queue','incoming_items','completed_items','other_exits','closing_queue','age_0_30','age_31_60','age_61_90','age_91_plus','sample_size','reviewed_items_with_findings']:
     if key in row: row[key]=int(row[key])
    records.append({**row,'record_ref':f'{row["source_id"]}:v{row["source_version"]}:{row["record_id"]}','file':str(rel),'kind':p.stem})
  elif p.suffix=='.md':
   front=text.split('---',2)[1]; meta=dict(line.split(': ',1) for line in front.strip().splitlines())
   for rid,statement in re.findall(r'^\[([A-Z]+-\d+)\] (.+)$',text,re.M):
    records.append({**meta,'record_id':rid,'record_ref':f'{meta["source_id"]}:v{meta["source_version"]}:{rid}','statement':statement,'file':str(rel),'kind':'narrative'})
 signature=hashlib.sha256(''.join(f['sha256'] for f in files).encode()).hexdigest()
 snapshot={'snapshot_id':'SNAP-'+signature[:12],'pack_version':'1.0.0','cutoff_at':'2026-10-23T17:00:00-04:00','synthetic':True,'members':[r['record_ref'] for r in records],'source_files':[{'path':f['path'],'sha256':f['sha256']} for f in files]}
 # Separate illustrative adoption telemetry, not agency measurements or source-pack evidence.
 participants=[]
 for i in range(10):
  baseline=60+i*2
  participants.append({'id':f'P-{i+1:02d}','role':'Pilot manager','unit_id':['UNIT-A','UNIT-B','UNIT-C'][i%3],'access':True,'trained':True,'verified':i<9,'cycle1':i<9,'cycle2':i<8,'baseline_minutes':baseline,'cycle1_minutes':baseline-8 if i<9 else 0,'cycle2_minutes':baseline-18 if i<8 else 0,'rules_clear':i<8,'support_minutes':15 if i<8 else 40,'barrier':'None recorded' if i<8 else ('Source tracing needs coaching' if i==9 else 'Reviewer availability'),'unsupported_approved_claims':0})
 adoption={'synthetic':True,'label':'Illustrative 10-manager pilot; independent from the operational source pack','participants':participants,'gates':[{'day':30,'inputs_approved':True,'support_owner':True},{'day':60,'inputs_approved':True,'support_owner':True},{'day':90,'inputs_approved':True,'support_owner':True}],'confirmed_disclosures':0,'near_misses':1,'costs':{'setup_hours':12,'coaching_hours':6,'hourly_rate':65,'license_allocation':200,'note':'Editable fictional assumptions; not OpenAI pricing or a business case.'}}
 bundle={'snapshot':snapshot,'files':files,'records':records,'rules':json.loads((SRC/'reference/briefing_rules.json').read_text()),'dictionary':json.loads((SRC/'reference/metric_dictionary.json').read_text()),'adoption':adoption}
 (ROOT/'data/briefing.json').write_text(json.dumps(bundle,indent=2)+'\n')
 (ROOT/'data/snapshot.json').write_text(json.dumps(snapshot,indent=2)+'\n')
 with zipfile.ZipFile(ROOT/'data/chatgpt-sources-only.zip','w',zipfile.ZIP_DEFLATED) as z:
  for p in sorted(out.rglob('*')):
   if p.is_file():z.write(p,'sources/'+str(p.relative_to(out)))
 print(f'Built {len(files)} source files; {len(records)} reference records; {snapshot["snapshot_id"]}. Evaluation excluded.')
if __name__=='__main__':build()

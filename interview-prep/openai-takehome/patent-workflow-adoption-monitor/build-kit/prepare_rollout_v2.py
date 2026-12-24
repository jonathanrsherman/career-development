"""Extend the preserved v1 fixture with sourced group labels and a workforce access plan."""
from pathlib import Path
import collections,csv,datetime as dt,hashlib,json,random,shutil,sqlite3
ROOT=Path(__file__).resolve().parents[1]
source=ROOT/'data'; dest=ROOT/'data-v2'
if dest.exists():raise SystemExit('data-v2 already exists; preserve outputs and choose a new version')
shutil.copytree(source,dest)
manifest=json.loads((dest/'manifest.json').read_text())
reference=json.loads((ROOT/'reference/uspto_technology_centers.json').read_text())
did=manifest['dataset_id'];db=sqlite3.connect(dest/'synthetic_adoption.sqlite');db.row_factory=sqlite3.Row
parent=did+':CENTER:0'
db.execute('UPDATE org_units SET parent_id=?,name=? WHERE kind=?',(parent,'Pending group label','examination_unit'))
for i,u in enumerate(reference['units']):db.execute('UPDATE org_units SET name=? WHERE id=?',(u['label'],did+':UNIT:'+str(i)))
# Distribute the retained pilot evenly across ten examination groups. This is a scenario allocation.
for e in db.execute('SELECT id FROM examiners').fetchall():
 i=int(e['id'].rsplit(':',1)[-1]);db.execute('UPDATE memberships SET unit_id=? WHERE examiner_id=?',(did+':UNIT:'+str(i%10),e['id']))
db.execute('DELETE FROM org_units WHERE id IN (?,?)',(did+':UNIT:10',did+':UNIT:11'))
db.execute('DELETE FROM org_units WHERE kind=? AND id<>?',('center',parent))
db.execute('UPDATE org_units SET name=? WHERE id=?',('Patent examination',parent))
db.commit()
for name in ['memberships','org_units']:
 rows=db.execute('SELECT * FROM '+name);headers=[c[0] for c in rows.description]
 with (dest/(name+'.csv')).open('w',newline='') as f:w=csv.writer(f);w.writerow(headers);w.writerows(rows)
manifest['counts']['org_units']=11
manifest['config'].update(units=10,centers=1)
manifest['extension_version']='2.0.0'
manifest['extension_note']='Preserves all v1 task and event observations; remaps the 300-examiner pilot evenly to nine Technology Centers plus CRU. Adds a separate 15,000-person access roster.'
config={'version':'2.0.0','employees':14000,'contractors_total':2000,'contractors_in_scope':1000,'total_access_target':15000,'workflow_pilot_examiners':300,'workflow_pilot_applications':6000,'staffing_basis':'User-provided planning assumptions, not verified headcounts','role_allocation_basis':'300 workflow pilot examiners; remaining employee roles unspecified with monitoring, evaluation and analytics access. Contractor permissions are role-scoped; no patent decision authority implied.','group_allocation_basis':'30 pilot examiners per group is an illustrative allocation, not actual Technology Center staffing.','source':reference['source_url']}
(ROOT/'reference/rollout_plan.json').write_text(json.dumps(config,indent=2))
licensed={r['examiner_id']:r['assigned_at'] for r in db.execute('SELECT * FROM licenses WHERE enabled=1')}
people=db.execute('SELECT * FROM examiners ORDER BY id').fetchall();members={r['examiner_id']:r['unit_id'] for r in db.execute('SELECT * FROM memberships')}
rows=[]
for e in people:rows.append({'person_id':e['id'],'employment_type':'employee','access_role':'workflow_pilot','unit_id':members[e['id']],'invited_at':e['invited_at'],'enabled_at':licensed.get(e['id'],''),'provenance':'illustrative'})
rng=random.Random(20261024);start=dt.datetime.fromisoformat(manifest['config']['start_date']).replace(tzinfo=dt.timezone.utc)
for kind,n,prefix in [('employee',13700,'STAFF'),('contractor',1000,'CONTRACTOR')]:
 for i in range(n):
  day=rng.choice([30,60,90]);invite=start+dt.timedelta(days=day,hours=14)
  enabled=(invite+dt.timedelta(days=rng.randint(1,10))).isoformat() if rng.random()<(.93 if kind=='employee' else .82) else ''
  rows.append({'person_id':f'ROLLOUT:{prefix}:{i:05d}','employment_type':kind,'access_role':'monitoring_evaluation_analytics','unit_id':'AGENCY','invited_at':invite.isoformat(),'enabled_at':enabled,'provenance':'illustrative'})
with (dest/'workforce_access.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
db.close()
manifest['sha256']={name:hashlib.sha256((dest/name).read_bytes()).hexdigest() for name in manifest['sha256']}
manifest['extensions']={'workforce_access.csv':{'rows':len(rows),'sha256':hashlib.sha256((dest/'workforce_access.csv').read_bytes()).hexdigest()}}
(dest/'manifest.json').write_text(json.dumps(manifest,indent=2))
print(json.dumps({'output':str(dest),'access_population':len(rows),'employees':sum(r['employment_type']=='employee' for r in rows),'contractors':sum(r['employment_type']=='contractor' for r in rows),'pilot':len(people),'groups':len(reference['units'])}))

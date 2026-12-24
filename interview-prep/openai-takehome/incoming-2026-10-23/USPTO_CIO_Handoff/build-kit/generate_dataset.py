"""Deterministic synthetic fixture generator. No AI, network, secrets or agency data."""
import argparse, csv, datetime as dt, hashlib, json, random, sqlite3
from pathlib import Path
VERSION='1.0.0'
p=argparse.ArgumentParser();p.add_argument('--out',default='generated');p.add_argument('--config',default=str(Path(__file__).with_name('scenario_config.json')));a=p.parse_args()
c=json.loads(Path(a.config).read_text());assert c['synthetic'] is True
out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
dbpath=out/'synthetic_adoption.sqlite'
if dbpath.exists():raise SystemExit('Output already contains a database. Choose a new directory to preserve reproducibility.')
rng=random.Random(c['seed']);db=sqlite3.connect(dbpath);db.executescript(Path(__file__).with_name('enterprise_schema.sql').read_text());d=c['dataset_id'];start=dt.datetime.fromisoformat(c['start_date']).replace(tzinfo=dt.timezone.utc);end=start+dt.timedelta(days=c['observation_days']-1,hours=23,minutes=59)
def stamp(day,hour=14):return (start+dt.timedelta(days=day,hours=hour)).isoformat()
def ins(t,**row):db.execute('INSERT INTO '+t+'('+','.join(row)+') VALUES('+','.join('?' for _ in row)+')',list(row.values()))
def did(kind,i):return d+':'+kind+':'+str(i)
ins('datasets',id=d,synthetic=1,seed=c['seed'],start_date=c['start_date'],cutoff=end.isoformat(),generator_version=VERSION)
for i in range(c['centers']):ins('org_units',id=did('CENTER',i),dataset_id=d,parent_id=None,name='Synthetic Center '+str(i+1),kind='center')
for i in range(c['units']):ins('org_units',id=did('UNIT',i),dataset_id=d,parent_id=did('CENTER',i%c['centers']),name='Synthetic Unit '+str(i+1),kind='examination_unit')
people=[];invitation_days=[c['baseline_days'],c['baseline_days']+30,c['baseline_days']+60]
for i in range(c['examiners']):
 eid=did('EX',i);unit=i%c['units'];wave=0 if i<20 else 1 if i<100 else 2;inv=invitation_days[wave];licensed=rng.random()>.10;trained=licensed and rng.random()>.15;passed=trained and rng.random()>.12;adopts=passed and rng.random()>(.42 if unit%4==0 else .18)
 ins('examiners',id=eid,dataset_id=d,display_name='Synthetic Examiner '+str(i+1).zfill(3),experience_band=rng.choice(['new','mid','experienced']),eligible=1,invited_at=stamp(inv),champion=int(i<c['units']))
 ins('memberships',id=did('MEM',i),dataset_id=d,examiner_id=eid,unit_id=did('UNIT',unit),valid_from=stamp(0),valid_to=None)
 if licensed:ins('licenses',id=did('LIC',i),dataset_id=d,examiner_id=eid,assigned_at=stamp(inv),revoked_at=None,enabled=1)
 if trained:ins('training',id=did('TRAIN',i),dataset_id=d,examiner_id=eid,activity_type='source_trace_and_uncertainty',occurred_at=stamp(inv+3),assessed=1,passed=int(passed),version='training-v1')
 if not licensed or not passed or rng.random()<.08:
  typ='access' if not licensed else 'training' if not passed else 'usability'
  ins('barriers',id=did('BARRIER',i),dataset_id=d,examiner_id=eid,category=typ,opened_at=stamp(inv+1),resolved_at=None if rng.random()<.6 else stamp(inv+12),note='Synthetic support scenario; no real personnel information.')
 for day in range(c['observation_days']):
  if (start+dt.timedelta(days=day)).weekday()<5:
   ins('opportunities',id=did('OPP',str(i)+'-'+str(day)),dataset_id=d,examiner_id=eid,day=(start+dt.timedelta(days=day)).date().isoformat(),task_count=rng.randint(0,4),coverage_known=int(rng.random()>.04))
 responded=rng.random()<.58
 ins('feedback',id=did('FEED',i),dataset_id=d,examiner_id=eid,invited_at=stamp(inv+14),responded_at=stamp(inv+17) if responded else None,clarity_rating=rng.randint(2,5) if responded else None,usefulness_rating=rng.randint(1,5) if responded else None,note='Synthetic feedback response' if responded else None)
 if trained and rng.random()<.3:ins('training',id=did('OFFICE-HOUR',i),dataset_id=d,examiner_id=eid,activity_type='office_hours',occurred_at=stamp(inv+10),assessed=0,passed=None,version='training-v1')
 people.append((eid,unit,inv,adopts))
cats=['claim_version','search_history','handoff_conflict','normal_external_wait','missing_inputs','stale_source']
stages=['intake','claims','search','assess','respond','allow','issue'];event_count=0;run_count=0
# Different sampling weights yield different docket sizes without declaring an agency distribution.
weights=[rng.uniform(.3,1.8) for _ in people]
for i in range(c['applications']):
 eid,unit,inv,adopts=rng.choices(people,weights=weights,k=1)[0];appid=did('APP',i);snapid=did('SNAP',i);fid=did('FIND',i);cat=cats[i%len(cats)];created=stamp(0,8)
 ins('applications',id=appid,dataset_id=d,title='Synthetic application '+str(i+1).zfill(5),complexity=rng.choice(['low','medium','high']),current_stage=rng.choices(stages,weights=[1,2,5,4,4,1,1],k=1)[0],confidentiality='synthetic_only')
 ins('assignments',id=did('ASSIGN',i),dataset_id=d,application_id=appid,examiner_id=eid,valid_from=stamp(0),valid_to=None)
 ins('snapshots',id=snapid,dataset_id=d,application_id=appid,cutoff=stamp(inv),pack_version=1)
 sourceids=[]
 for j in range(2):
  sid=did('SRC',str(i)+'-'+str(j))
  passages={
   'claim_version':['The entered claims are version 3 and add a compensation feature.','The supplied search note references claims version 2 and contains no assessment of the new feature. This alone does not prove an inadequate search.'],
   'search_history':['A note reports that AI similarity search was used.','The supplied package omits query emphasis and search history export references; the official file has not been checked.'],
   'handoff_conflict':['Operations reports access ready for the review handoff.','IT reports the relevant permission request still pending; no accepted owner and target date are supplied.'],
   'normal_external_wait':['An examination action was sent and an applicant response interval is open.','No authoritative response deadline or overdue determination is supplied. Ordinary external waiting is not an established internal delay.'],
   'missing_inputs':['An operations receipt note reports a reply received.','The actual reply and entered claim version are absent from the supplied package; their official status needs verification.'],
   'stale_source':['The draft cites an earlier reviewer note.','A later return note asks for a consistency correction; the draft package does not record its disposition.']}
  body=f'Synthetic {cat} evidence passage {j+1} for {appid}. '+passages[cat][j]
  ins('source_records',id=sid,dataset_id=d,application_id=appid,version=1,created_at=created,record_ref=f'{appid}:pack1:record{j+1}:v1',body=body,sha256=hashlib.sha256(body.encode()).hexdigest());ins('snapshot_members',snapshot_id=snapid,record_id=sid);sourceids.append(sid)
 ins('findings',id=fid,dataset_id=d,application_id=appid,snapshot_id=snapid,category=cat,severity='info' if cat=='normal_external_wait' else rng.choice(['medium','high']),opened_at=stamp(inv+4,9),due_at=None)
 for j,sid in enumerate(sourceids):ins('finding_evidence',finding_id=fid,record_id=sid,relationship='contextualizes' if cat=='normal_external_wait' else 'supports' if j==0 else 'requires_verification')
 if not adopts or rng.random()<.45:continue
 first=inv+5+rng.randint(0,10);times=1 if rng.random()<.35 else 2
 for repeat in range(times):
  day=first+repeat*8
  if day>=c['observation_days']-2:continue
  rid=did('RUN',run_count);run_count+=1;complete=rng.random()>.12;effort=round(rng.uniform(12,65),1);elapsed=effort+rng.uniform(2,100);beg=dt.datetime.fromisoformat(stamp(day,9));fin=beg+dt.timedelta(minutes=elapsed)
  ins('runs',id=rid,dataset_id=d,application_id=appid,examiner_id=eid,snapshot_id=snapid,started_at=beg.isoformat(),completed_at=fin.isoformat() if complete else None,effort_minutes=effort if complete else None)
  def event(typ,at,payload):
   global event_count
   ident=did('EV',event_count);event_count+=1;ins('workflow_events',id=ident,schema_version=1,synthetic=1,actor_id=eid,dataset_id=d,request_id=ident,examiner_id=eid,application_id=appid,run_id=rid,finding_id=fid,event_type=typ,occurred_at=at,recorded_at=at,source_system='synthetic_generator',provenance='synthetic_fixture',payload=json.dumps(payload))
  event('run_started',beg.isoformat(),{})
  if complete:
   event('evidence_reviewed',(beg+dt.timedelta(minutes=4)).isoformat(),{'disposition':rng.choice(['verified','hold','revise']),'human_confirmed':True,'source_refs':sourceids})
   event('cycle_completed',fin.isoformat(),{'effort_minutes':effort})
   if repeat==0 and cat!='normal_external_wait' and rng.random()<.55:
    for step in range(3):event('checklist_completed',(fin+dt.timedelta(minutes=step+1)).isoformat(),{'step_index':step,'human_confirmed':True})
    event('finding_reported_addressed',(fin+dt.timedelta(minutes=8)).isoformat(),{'human_confirmed':True,'source_refs':sourceids})
    if rng.random()<.18:event('finding_reopened',(fin+dt.timedelta(days=2)).isoformat(),{'reason':'Synthetic unresolved dependency returned'})
   if rng.random()<.8:
    pair=did('PAIR',rid);base=round(effort*rng.uniform(.72,1.6),1)
    for phase,value in [('baseline',base),('workflow',effort)]:
     tokens=None if phase=='baseline' or rng.random()<.7 else rng.randint(1500,9000)
     ins('measurements',id=pair+':'+phase,dataset_id=d,pair_id=pair,application_id=appid,run_id=rid if phase=='workflow' else None,phase=phase,scope='one preparation and review task',effort_minutes=value,manual_minutes=round(value*rng.uniform(.6,.95),1),token_count=tokens,step_count=rng.randint(5,14),execution_seconds=None if phase=='baseline' else round(rng.uniform(10,90),1),automated_steps=0 if phase=='baseline' else rng.randint(1,4),method='synthetic_fixture',recorded_at=stamp(rng.randrange(c['baseline_days'])) if phase=='baseline' else fin.isoformat())
   if run_count%5==0:
    claims=10;sup=claims-rng.choices([0,1,2],weights=[8,2,1],k=1)[0]
    ins('quality_reviews',id=did('QUAL',rid),dataset_id=d,run_id=rid,reviewed_at=(fin+dt.timedelta(hours=3)).isoformat(),sampled_claims=claims,supported_claims=sup,missed_critical_issues=int(rng.random()<.03),method='synthetic_independent_review_fixture')
  telemetry=rng.random()<.5;it=rng.randint(1000,8000) if telemetry else None;ot=rng.randint(200,1000) if telemetry else None;cost=round((it*c['illustrative_input_usd_per_million']+ot*c['illustrative_output_usd_per_million'])/1e6,6) if telemetry else None
  ins('tool_calls',id=did('CALL',rid),dataset_id=d,run_id=rid,occurred_at=beg.isoformat(),model_version='illustrative-model-v1',input_tokens=it,cached_input_tokens=rng.randint(0,it//2) if telemetry else None,output_tokens=ot,cost_usd=cost,cost_basis='illustrative scenario rates; not actual provider prices',retry_count=rng.choices([0,1,2],weights=[9,2,1],k=1)[0],latency_ms=rng.randint(1000,60000),stop_reason=rng.choice([None,None,None,'step_limit','no_progress','timeout']))
for i,(sev,confirmed,disclosure,contained) in enumerate([('low',0,0,True),('high',1,0,True),('high',1,1,False)]):
 ins('incidents',id=did('INC',i),dataset_id=d,severity=sev,confirmed=confirmed,unauthorized_disclosure=disclosure,detected_at=stamp(65+i*10),contained_at=stamp(65+i*10,16) if contained else None,source_coverage_known=1,description='Synthetic incident test scenario only; no actual disclosure occurred.')
for n,gate in enumerate([30,60,90]):
 ins('governance_decisions',id=did('GATE',gate),dataset_id=d,gate_day=gate,owner_role='proposed CIO sponsor',status=['conditional','revise','pause_affected_use'][n],decision_at=stamp(c['baseline_days']+gate-1),evidence_refs=json.dumps(['synthetic_quality_reviews','synthetic_incidents','synthetic_training']),conditions='Synthetic gate fixture. Requires authorized owners to review evidence; no real approval granted.')
db.commit()
# Counter fixtures preserve validation edge cases without pretending they are events.
edge={'synthetic':True,'observed_zero':0,'missing_token_count':None,'duplicate_event_policy':'Deduplicate before aggregation; no duplicate raw IDs are inserted.','late_event_policy':'Use occurred and recorded time; restate affected aggregates.','production_required_cases':['reassignment','access_revocation','late_event','permission_denial','complementary_suppression']}
(out/'edge_case_contract.json').write_text(json.dumps(edge,indent=2))
tables=[r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")];counts={}
for t in tables:
 cur=db.execute('SELECT * FROM '+t);rows=cur.fetchall();counts[t]=len(rows)
 with (out/(t+'.csv')).open('w',newline='') as f:w=csv.writer(f);w.writerow([col[0] for col in cur.description]);w.writerows(rows)
db.close();hashes={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(out.iterdir()) if f.is_file()}
manifest={'dataset_id':d,'synthetic':True,'generator_version':VERSION,'config':c,'cutoff':end.isoformat(),'counts':counts,'sha256':hashes,'limitations':['No real USPTO data','No actual model usage or agency outcomes','Seeded rates and prices are scenario assumptions','Additional edge cases listed in edge_case_contract.json require dashboard acceptance fixtures']}
(out/'manifest.json').write_text(json.dumps(manifest,indent=2));print(json.dumps({'synthetic':True,'tables':len(tables),'examiners':counts['examiners'],'applications':counts['applications'],'runs':counts['runs'],'out':str(out)}))

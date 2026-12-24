#!/usr/bin/env python3
"""Validate schema, arithmetic, provenance, timing, teaching conditions and reproduction.
Exits nonzero on an accidental inconsistency. Evaluation is never a model source.
"""
import argparse, contextlib, csv, hashlib, importlib.util, io, json, re, shutil, tempfile
from datetime import date, datetime, timedelta
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]
COMMON='record_id source_id source_version unit_id period_start period_end updated_at'
SCHEMAS={
 'operational_metrics.csv':(COMMON+' opening_queue incoming_items completed_items other_exits closing_queue age_0_30 age_31_60 age_61_90 age_91_plus owner_role synthetic').split(),
 'quality_reviews.csv':(COMMON+' sample_size reviewed_items_with_findings review_method owner_role synthetic').split(),
 'issues_and_actions.csv':'issue_id unit_id category status opened_at updated_at owner_role due_date decision_requested proposed_action supporting_record_ids resolution_note synthetic'.split(),
 'reference/ownership.csv':(COMMON+' owner_role responsibility synthetic').split()}
NUMS='opening_queue incoming_items completed_items other_exits closing_queue age_0_30 age_31_60 age_61_90 age_91_plus'.split()

def validate(root):
    checks=[]; errors=[]; conditions=[]
    def check(label, ok):
        checks.append({'check':label,'passed':bool(ok)})
        if not ok: errors.append(label)
    def timestamp(value):
        t=datetime.fromisoformat(value)
        if t.tzinfo is None: raise ValueError('Timestamp must include timezone: '+value)
        return t
    try:
        scenario=json.loads((root/'scenario.json').read_text()); cutoff=timestamp(scenario['reporting_cutoff'])
        units=scenario['units']; periods=scenario['periods']; latest=periods[-1]
        check('Seed and supported scenario configuration',isinstance(scenario['seed'],int) and units==['UNIT-A','UNIT-B','UNIT-C'] and scenario['reporting_dates']==['2026-10-16','2026-10-23'] and scenario['stale_quality_unit']=='UNIT-C')
        check('Two consecutive seven-day reporting periods',len(periods)==2 and all(date.fromisoformat(p['end'])-date.fromisoformat(p['start'])==timedelta(days=6) for p in periods) and date.fromisoformat(periods[1]['start'])-date.fromisoformat(periods[0]['end'])==timedelta(days=1))
        check('Cutoff covers latest reporting day',cutoff.date()==date.fromisoformat(latest['end']))
        tables={}; records={}; narrative={}; metadata=[]
        for filename, schema in SCHEMAS.items():
            with (root/'sources'/filename).open(newline='') as f:
                reader=csv.DictReader(f); check(filename+' exact schema',reader.fieldnames==schema); rows=list(reader)
            tables[filename]=rows
            for row in rows:
                rid=row.get('record_id',row.get('issue_id')); check('Unique ID '+str(rid),bool(rid) and rid not in records); records[rid]=row
                check(rid+' synthetic marker',row['synthetic']=='true')
                check(rid+' valid unit and owner',row['unit_id'] in units and bool(row['owner_role']))
                check(rid+' timestamp at or before cutoff',timestamp(row['updated_at'])<=cutoff)
                if 'period_start' in row:
                    check(rid+' valid reporting window',({'start':row['period_start'],'end':row['period_end']} in periods if filename!='reference/ownership.csv' else row['period_start']==periods[0]['start'] and row['period_end']==periods[-1]['end']))
                    check(rid+' update follows period',timestamp(row['updated_at']).date()>=date.fromisoformat(row['period_end']))
                    check(rid+' source version',row['source_version']==str(scenario['source_version']))
        for p in sorted((root/'sources/updates').glob('*.md')):
            text=p.read_text(); front=text.split('---',2)[1]
            m=dict(line.split(': ',1) for line in front.strip().splitlines()); metadata.append(m)
            check(p.name+' metadata schema',set(m)==set('source_id source_version unit_id period_start period_end updated_at owner_role synthetic'.split()))
            check(p.name+' synthetic and valid metadata',m['synthetic']=='true' and m['unit_id'] in units+['ALL'] and m['source_version']==str(scenario['source_version']) and m['period_start']==latest['start'] and m['period_end']==latest['end'] and timestamp(m['updated_at'])<=cutoff)
            check(p.name+' observations and questions separated','## Reported observations' in text and '## Unresolved questions' in text and ('## Proposed actions' in text or '## Agreed action' in text))
            for rid,body in re.findall(r'^\[([A-Z]+-\d+)\] (.+)$',text,re.M):
                check('Unique paragraph '+rid,rid not in records); records[rid]=m; narrative[rid]=body
        reference={}
        for name in ['metric_dictionary','briefing_rules']:
            obj=json.loads((root/f'sources/reference/{name}.json').read_text()); reference[name]=obj; m=obj['metadata']; metadata.append(m)
            check(name+' traceable synthetic metadata',set(m)==set('source_id source_version unit_id period_start period_end updated_at owner_role synthetic'.split()) and m['synthetic'] is True and m['source_version']==scenario['source_version'] and m['unit_id']=='ALL' and timestamp(m['updated_at'])<=cutoff)
        rules=reference['briefing_rules']; check('Rules and scenario agree on cutoff',rules['reporting_cutoff']==scenario['reporting_cutoff'] and rules['latest_period']==latest)
        check('No answer key in source tree',not any('expected_findings' in p.name or 'validation_report' in p.name or p.name=='scenario.json' for p in (root/'sources').rglob('*')))
        ownership={(r['unit_id'],r['owner_role']) for r in tables['reference/ownership.csv']}
        for rid,row in records.items():
            check(rid+' role is owned',all((unit,row['owner_role']) in ownership for unit in (units if row['unit_id']=='ALL' else [row['unit_id']])))
        ops=tables['operational_metrics.csv']; quality=tables['quality_reviews.csv']; issues=tables['issues_and_actions.csv']
        check('One operations row per unit per period',len(ops)==6 and len({(r['unit_id'],r['period_end']) for r in ops})==6)
        for r in ops:
            rid=r['record_id']
            check(rid+' nonnegative integers',all(re.fullmatch(r'\d+',r[k]) for k in NUMS))
            n={k:int(r[k]) for k in NUMS}
            check(rid+' queue reconciliation',n['closing_queue']==n['opening_queue']+n['incoming_items']-n['completed_items']-n['other_exits'])
            check(rid+' aging reconciliation',n['closing_queue']==sum(n[k] for k in NUMS if k.startswith('age_')))
        for unit in units:
            pair=sorted([r for r in ops if r['unit_id']==unit],key=lambda r:r['period_end'])
            check(unit+' continuity',len(pair)==2 and pair[0]['closing_queue']==pair[1]['opening_queue'])
        stale=[]
        check('One supplied quality report per unit',len(quality)==3 and {r['unit_id'] for r in quality}==set(units))
        for r in quality:
            n=int(r['sample_size']); found=int(r['reviewed_items_with_findings']); rid=r['record_id']
            matching=[x for x in ops if x['unit_id']==r['unit_id'] and x['period_end']==r['period_end']]
            check(rid+' valid sample denominator',0<=found<=n and len(matching)==1 and n<=int(matching[0]['completed_items']))
            check(rid+' nonrandom method explicit','Non-random' in r['review_method'])
            age=(cutoff-timestamp(r['updated_at'])).total_seconds()/3600
            if age>rules['freshness']['quality_max_age_hours']: stale.append((rid,age))
        check('Exactly one stale report, 170 hours old',stale==[('QUAL-003',170.0)])
        check('Exactly one quality report outside current period',[r['record_id'] for r in quality if r['period_end']!=latest['end']]==['QUAL-003'])
        missing=[]
        for r in issues:
            rid=r['issue_id']; check(rid+' valid status',r['status'] in ['open','awaiting_clarification','action_agreed','resolved'])
            check(rid+' chronological issue timestamps',timestamp(r['opened_at'])<=timestamp(r['updated_at'])<=cutoff)
            check(rid+' source references resolve',all(ref in records for ref in r['supporting_record_ids'].split(';')))
            check(rid+' resolution status consistent',bool(r['resolution_note'])==(r['status']=='resolved'))
            if r['due_date']: check(rid+' due date valid',date.fromisoformat(r['due_date'])>=timestamp(r['opened_at']).date())
            else: missing.append(rid)
        check('Exactly one missing action due date',missing==['ISS-002'] and records['ISS-002']['status']=='action_agreed')
        for rid,body in narrative.items():
            refs=re.findall(r'\b(?:MET-\d{2}-\d|QUAL-\d{3}|ISS-\d{3}|OPS-\d{3}|IT-\d{3}|WF-\d{3})\b',body)
            check(rid+' embedded references resolve',all(ref in records for ref in refs))
        old=[r for r in ops if r['period_end']==periods[0]['end']]; new=[r for r in ops if r['period_end']==latest['end']]
        total=lambda rows,k:sum(int(r[k]) for r in rows)
        q0=total(old,'closing_queue'); q1=total(new,'closing_queue'); a0=total(old,'age_91_plus'); a1=total(new,'age_91_plus')
        check('Queue grows for aggregate and every unit',q1>q0 and all(int(next(r for r in new if r['unit_id']==u)['closing_queue'])>int(next(r for r in old if r['unit_id']==u)['closing_queue']) for u in units))
        check('Aging count and share increase',a1>a0 and a1/q1>a0/q0)
        check('Readiness conflict explicit','search access is restored' in narrative['OPS-001'] and 'validation remains incomplete' in narrative['IT-001'])
        answer=json.loads((root/'evaluation/expected_findings.json').read_text()); expected=answer['expected_calculations']; tolerance=answer['calculation_tolerance']
        calc={'previous_closing':q0,'current_closing':q1,'queue_change':q1-q0,'queue_growth_pct':round(100*(q1-q0)/q0,2),'previous_91_plus':a0,'current_91_plus':a1,'aged_count_change':a1-a0,'previous_aged_share_pct':round(100*a0/q0,2),'current_aged_share_pct':round(100*a1/q1,2),'aged_share_change_pp':round(100*a1/q1-100*a0/q0,2),'current_incoming':total(new,'incoming_items'),'current_completed':total(new,'completed_items'),'current_other_exits':total(new,'other_exits'),'training_completed':18,'training_total':20,'training_pct':90}
        for key,value in calc.items(): check('Answer calculation '+key,abs(expected[key]-value)<=tolerance)
        for r in quality:
            ans=next(x for x in expected['quality'] if x['record_id']==r['record_id'])
            check('Answer quality '+r['record_id'],ans['sample_size']==int(r['sample_size']) and ans['items_with_findings']==int(r['reviewed_items_with_findings']) and abs(ans['finding_rate_pct']-100*int(r['reviewed_items_with_findings'])/int(r['sample_size']))<=tolerance)
        check('Five expected findings',len(answer['findings'])==5 and len({f['finding_id'] for f in answer['findings']})==5)
        for f in answer['findings']:
            check(f['finding_id']+' evaluation schema and references',set(f)==set('finding_id type supporting_record_ids expected_conclusion required_human_action unsupported_conclusions'.split()) and all(r in records for r in f['supporting_record_ids']) and bool(f['required_human_action']) and bool(f['unsupported_conclusions']))
        check('Narrative numerical claims match data',f'from {q0} items' in narrative['OPS-002'] and f'to {q1} on' in narrative['OPS-002'] and f'(+{calc["queue_growth_pct"]:.2f}%)' in narrative['OPS-002'] and f'from {a0} to {a1}' in narrative['OPS-003'])
        conditions=[{'condition':'growing_queue','status':'expected','detail':f'{q0} → {q1}; +{calc["queue_growth_pct"]:.2f}%; below illustrative 5% escalation threshold.'},{'condition':'aging_work','status':'expected','detail':f'{a0} → {a1}; share +{calc["aged_share_change_pp"]:.2f} percentage points; above illustrative 2-point threshold.'},{'condition':'conflicting_readiness_updates','status':'expected','records':['OPS-001','IT-001']},{'condition':'missing_action_date','status':'expected','records':['ISS-002','WF-002']},{'condition':'stale_quality_report','status':'expected','records':['QUAL-003'],'age_hours':170,'max_age_hours':168}]
        # Exact regeneration detects unapproved prose, numeric or metadata drift as well as nondeterminism.
        spec=importlib.util.spec_from_file_location('pack_generator',root/'scripts/generate_dataset.py'); module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory(prefix='uspto-reproduce-') as tmp:
            clean=Path(tmp); shutil.copy2(root/'scenario.json',clean/'scenario.json'); module.ROOT=clean
            with contextlib.redirect_stdout(io.StringIO()): module.generate()
            expected_files=sorted(p.relative_to(clean) for p in clean.rglob('*') if p.is_file() and p.name!='scenario.json')
            actual_sources={p.relative_to(root) for p in (root/'sources').rglob('*') if p.is_file()}
            check('Source tree contains only generated model inputs',actual_sources=={p for p in expected_files if p.parts[0]=='sources'})
            for rel in expected_files: check('Reproducible bytes: '+str(rel),(root/rel).exists() and (root/rel).read_bytes()==(clean/rel).read_bytes())
    except Exception as e:
        errors.append(f'{type(e).__name__}: {e}')
    hashes={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for folder in ['sources','scripts'] for p in sorted((root/folder).rglob('*')) if p.is_file() and '__pycache__' not in p.parts}
    for name in ['scenario.json','evaluation/expected_findings.json']:
        p=root/name
        if p.exists(): hashes[name]=hashlib.sha256(p.read_bytes()).hexdigest()
    report={'validator_version':'1.0.0','status':'PASS' if not errors else 'FAIL','synthetic':True,'reporting_cutoff': '2026-10-23T17:00:00-04:00','checks_run':len(checks),'checks_passed':sum(c['passed'] for c in checks),'errors':errors,'expected_scenario_conditions':conditions,'checks':checks,'sha256':hashes,'note':'Deterministic report omits wall-clock timestamp. Hashes pin input bytes; deliberate conditions do not waive structural/arithmetic validation.'}
    (root/'evaluation').mkdir(exist_ok=True); (root/'evaluation/validation_report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(f'{report["status"]}: {report["checks_passed"]}/{len(checks)} checks passed; {len(errors)} errors; {len(conditions)} expected conditions.')
    for error in errors: print('ERROR:',error)
    return not errors
if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--root',type=Path,default=BASE); args=parser.parse_args()
    raise SystemExit(0 if validate(args.root.resolve()) else 1)

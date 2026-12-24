"""Read-only analytical layer for a synthetic CIO demonstration. No external systems."""
import collections, csv, datetime as dt, hashlib, io, json, sqlite3, statistics
from pathlib import Path
from zoneinfo import ZoneInfo
ROOT=Path(__file__).resolve().parent
TZ=ZoneInfo('America/New_York')
VERSION='1.0.0'
DATASET='SYN-USPTO-ROLLOUT-V1'

def instant(value):
    x=dt.datetime.fromisoformat(value)
    return x.replace(tzinfo=dt.timezone.utc) if x.tzinfo is None else x

def day(value):
    return instant(value).astimezone(TZ).date() if 'T' in value else dt.date.fromisoformat(value)

def week(value):
    d=day(value); return (d-dt.timedelta(days=d.weekday())).isoformat()

def active(row, at, start='valid_from', end='valid_to'):
    return instant(row[start])<=instant(at) and (not row.get(end) or instant(at)<instant(row[end]))

def ratio(n,d): return round(100*n/d,2) if d else None

def median(values): return round(statistics.median(values),3) if values else None

def fresh(last,cutoff,max_hours=24):
    return 'unknown' if not last else 'fresh' if 0<=(instant(cutoff)-instant(last)).total_seconds()/3600<=max_hours else 'stale'

def deduplicate(events,dataset,cutoff):
    result={}
    for e in events:
        if e['dataset_id']!=dataset: continue
        if e['schema_version']!=1: raise ValueError('Unsupported event schema version')
        if instant(e['occurred_at'])>instant(cutoff) or instant(e['recorded_at'])>instant(cutoff): continue
        key=(e['source_system'],e['id'])
        if key in result and result[key]!=e: raise ValueError('Conflicting duplicate event')
        result[key]=e
    return sorted(result.values(),key=lambda e:(e['occurred_at'],e['id']))

def paired_stats(pairs,field='effort_minutes'):
    diffs=[b[field]-w[field] for b,w in pairs if b[field] is not None and w[field] is not None]
    return {'n':len(diffs),'median':median(diffs),'hours':round(sum(diffs)/60,3) if diffs else None,'negative':sum(v<0 for v in diffs),'differences':diffs}

def safe_breakdown(rows):
    # Entire breakdown withheld, including its total, if even one nonempty cell is small.
    return [] if any(0<r['people']<10 for r in rows) else rows

def resolution_episodes(events,cutoff):
    grouped=collections.defaultdict(list)
    for e in events:
        if e.get('finding_id'): grouped[e['finding_id']].append(e)
    closed=[]; pending=[]; reopened=0; unattested=0
    for fid,items in grouped.items():
        opened=None
        for e in sorted(items,key=lambda x:x['occurred_at']):
            p=json.loads(e['payload']) if isinstance(e['payload'],str) else e['payload']
            if e['event_type']=='evidence_reviewed' and p.get('human_confirmed') and p.get('disposition')=='verified' and opened is None:
                opened=e['occurred_at']
            elif e['event_type']=='finding_reopened':
                reopened+=1
                if opened is None: opened=e['occurred_at']
            elif e['event_type']=='finding_reported_addressed':
                if opened is not None and p.get('human_confirmed'):
                    closed.append({'finding':fid,'start':opened,'end':e['occurred_at'],'hours':(instant(e['occurred_at'])-instant(opened)).total_seconds()/3600}); opened=None
                else: unattested+=1
        if opened: pending.append({'finding':fid,'start':opened,'age_days':(instant(cutoff)-instant(opened)).total_seconds()/86400})
    return {'closed':closed,'pending':pending,'reopened':reopened,'without_verified_start':unattested}

class Monitor:
    def __init__(self, directory=ROOT/'data-v2'):
        self.manifest=json.loads((directory/'manifest.json').read_text())
        if self.manifest['dataset_id']!=DATASET or self.manifest['generator_version']!=VERSION or self.manifest['synthetic'] is not True:
            raise ValueError('Unsupported dataset or generator version')
        dbpath=directory/'synthetic_adoption.sqlite'
        if hashlib.sha256(dbpath.read_bytes()).hexdigest()!=self.manifest['sha256'][dbpath.name]: raise ValueError('Database hash mismatch')
        db=sqlite3.connect(f'file:{dbpath}?mode=ro',uri=True); db.row_factory=sqlite3.Row
        self.tables={}
        for table, in db.execute("SELECT name FROM sqlite_master WHERE type='table'"):
            cols=[r[1] for r in db.execute('PRAGMA table_info('+table+')')]
            if 'dataset_id' in cols:
                self.tables[table]=[dict(r) for r in db.execute('SELECT * FROM '+table+' WHERE dataset_id=?',(DATASET,))]
        db.close()
        self.people={r['id']:r for r in self.tables['examiners']}; self.apps={r['id']:r for r in self.tables['applications']}
        self.members=collections.defaultdict(list);self.licenses=collections.defaultdict(list);self.assignments=collections.defaultdict(list)
        for r in self.tables['memberships']:self.members[r['examiner_id']].append(r)
        for r in self.tables['licenses']:self.licenses[r['examiner_id']].append(r)
        for r in self.tables['assignments']:self.assignments[r['application_id']].append(r)
        self.rollout_plan=json.loads((ROOT/'reference/rollout_plan.json').read_text())
        self.org_reference=json.loads((ROOT/'reference/uspto_technology_centers.json').read_text())
        with (directory/'workforce_access.csv').open() as f:self.workforce=list(csv.DictReader(f))
        expected=self.manifest['extensions']['workforce_access.csv']['sha256']
        if hashlib.sha256((directory/'workforce_access.csv').read_bytes()).hexdigest()!=expected:raise ValueError('Workforce hash mismatch')
        self.contract=json.loads((ROOT/'build-kit/metric_contract.json').read_text())
        self.definitions={m['id']:m['definition'] for m in self.contract['metrics']}
    def enabled(self,eid,at):
        return any(r['enabled'] and active(r,at,'assigned_at','revoked_at') for r in self.licenses[eid])
    def member(self,eid,at,unit='all'):
        return any(active(r,at) and (unit=='all' or r['unit_id']==unit) for r in self.members[eid])
    def assigned(self,eid,app,at):
        return any(r['examiner_id']==eid and active(r,at) for r in self.assignments[app])
    def rollout(self,cutoff):
        groups=[]
        for kind in ['employee','contractor']:
            rows=[r for r in self.workforce if r['employment_type']==kind]
            groups.append({'type':kind,'target':len(rows),'invited':sum(instant(r['invited_at'])<=instant(cutoff) for r in rows),'enabled':sum(bool(r['enabled_at']) and instant(r['enabled_at'])<=instant(cutoff) for r in rows)})
        return dict(self.rollout_plan,groups=groups,enabled=sum(g['enabled'] for g in groups),invited=sum(g['invited'] for g in groups),scope='Organization-wide; independent of examiner cohort filters',cutoff=cutoff)
    def options(self):
        return {'units':[{'id':u['id'],'label':u['name']} for u in self.tables['org_units'] if u['kind']=='examination_unit'],
                'experience':sorted({p['experience_band'] for p in self.people.values()}),'complexity':sorted({a['complexity'] for a in self.apps.values()}),
                'stage':sorted({a['current_stage'] for a in self.apps.values()}),'start':self.manifest['config']['start_date'],'end':day(self.manifest['cutoff']).isoformat()}
    def filters(self,raw):
        defaults={'start':self.manifest['config']['start_date'],'end':day(self.manifest['cutoff']).isoformat(),'unit':'all','wave':'all','experience':'all','complexity':'all','stage':'all','condition':'paired','telemetry':'all','role':'cio','data_mode':'illustrative'}
        if any(k not in defaults for k in raw): raise ValueError('Unsupported filter')
        f=defaults|raw;opts=self.options()
        allowed={'unit':['all']+[u['id'] for u in opts['units']],'wave':['all','1','2','3'],'experience':['all']+opts['experience'],'complexity':['all']+opts['complexity'],'stage':['all']+opts['stage'],'condition':['paired','baseline','workflow'],'telemetry':['all','known','missing'],'role':['cio','analyst','supervisor'],'data_mode':['illustrative']}
        for k,vs in allowed.items():
            if f[k] not in vs: raise ValueError('Invalid '+k)
        if not opts['start']<=f['start']<=f['end']<=opts['end']: raise ValueError('Choose dates within the fixture window')
        dt.date.fromisoformat(f['start']);dt.date.fromisoformat(f['end'])
        if f['role']=='supervisor':f['unit']=opts['units'][0]['id'] # Deliberately fixed simulated unit, not security.
        return f
    def report(self,raw=None):
        f=self.filters(raw or {});T=self.tables
        cutoff=min(instant(self.manifest['cutoff']),dt.datetime.combine(day(f['end']),dt.time.max,tzinfo=TZ)).isoformat()
        def within(value):return bool(value) and f['start']<=day(value).isoformat()<=f['end'] and instant(value)<=instant(cutoff)
        def wave(e):return 1 if (day(e['invited_at'])-day(self.manifest['config']['start_date'])).days<60 else 2 if (day(e['invited_at'])-day(self.manifest['config']['start_date'])).days<90 else 3
        candidates={e['id'] for e in self.people.values() if e['eligible'] and (f['experience']=='all' or e['experience_band']==f['experience']) and (f['wave']=='all' or str(wave(e))==f['wave'])}
        cohort={eid for eid in candidates if self.member(eid,cutoff,f['unit'])}
        def at(eid,time):return eid in candidates and self.member(eid,time,f['unit'])
        def case_ok(app):
            a=self.apps[app];return (f['complexity']=='all' or a['complexity']==f['complexity']) and (f['stage']=='all' or a['current_stage']==f['stage'])
        case_filter=f['complexity']!='all' or f['stage']!='all'
        apps={app for app in self.apps if case_ok(app) and any(r['examiner_id'] in cohort and active(r,cutoff) for r in self.assignments[app])}
        events=deduplicate(T['workflow_events'],DATASET,cutoff)
        events=[e for e in events if at(e['examiner_id'],e['occurred_at']) and case_ok(e['application_id']) and self.assigned(e['examiner_id'],e['application_id'],e['occurred_at'])]
        byrun=collections.defaultdict(list)
        for e in events:byrun[e['run_id']].append(e)
        runs=[r for r in T['runs'] if within(r['started_at']) and at(r['examiner_id'],r['started_at']) and case_ok(r['application_id']) and self.assigned(r['examiner_id'],r['application_id'],r['started_at'])]
        runmap={r['id']:r for r in runs}
        def reviewed(r):
            ev=byrun[r['id']]; reviews=[e for e in ev if e['event_type']=='evidence_reviewed' and json.loads(e['payload']).get('human_confirmed')]
            return bool(r['completed_at'] and within(r['completed_at']) and r['effort_minutes'] is not None and reviews and any(e['event_type']=='cycle_completed' for e in ev))
        completed=[r for r in runs if reviewed(r)];completed_ids={r['id'] for r in completed}
        enabled={eid for eid in cohort if self.enabled(eid,cutoff)}
        invited={eid for eid in cohort if self.people[eid]['invited_at'] and instant(self.people[eid]['invited_at'])<=instant(cutoff)}
        training=[t for t in T['training'] if at(t['examiner_id'],t['occurred_at']) and instant(t['occurred_at'])<=instant(cutoff)]
        assessments={t['examiner_id']:t for t in sorted(training,key=lambda r:r['occurred_at']) if t['assessed']}
        passed={eid for eid,t in assessments.items() if t['passed']==1}
        opp=[o for o in T['opportunities'] if within(o['day']) and at(o['examiner_id'],o['day']+'T16:00:00-04:00') and self.enabled(o['examiner_id'],o['day']+'T16:00:00-04:00')]
        oppweeks=collections.defaultdict(set); usedweeks=collections.defaultdict(set)
        for o in opp:
            if o['coverage_known'] and o['task_count']>0:oppweeks[week(o['day'])].add(o['examiner_id'])
        for r in completed:
            if self.enabled(r['examiner_id'],r['completed_at']):usedweeks[week(r['completed_at'])].add(r['examiner_id'])
        trend=[]
        d=day(week(f['start']));end=day(f['end'])
        while d<=end:
            w=d.isoformat();den=oppweeks[w];num=usedweeks[w]&den
            # Empty opportunity weeks carry no inferred 0% rate.
            trend.append({'week':w,'people':len(den),'users':len(num),'rate':ratio(len(num),len(den)),'partial':d<day(f['start']) or d+dt.timedelta(days=6)>end})
            d+=dt.timedelta(days=7)
        oppby=collections.Counter(eid for ids in oppweeks.values() for eid in ids)
        useby=collections.Counter(eid for w,ids in usedweeks.items() for eid in ids&oppweeks[w])
        repeatbase={eid for eid,n in oppby.items() if n>=2};repeat={eid for eid in repeatbase if useby[eid]>=2}
        lastfull=next((r for r in reversed(trend) if not r['partial']),None)
        pairsby=collections.defaultdict(dict)
        for m in T['measurements']:
            if instant(m['recorded_at'])<=instant(cutoff):pairsby[m['pair_id']][m['phase']]=m
        pairs=[(p['baseline'],p['workflow']) for p in pairsby.values() if set(p)=={'baseline','workflow'} and p['workflow']['run_id'] in completed_ids and p['baseline']['application_id']==p['workflow']['application_id'] and p['baseline']['scope']==p['workflow']['scope']]
        ps=paired_stats(pairs);manual=paired_stats(pairs,'manual_minutes');steps=paired_stats(pairs,'step_count');tokens=paired_stats(pairs,'token_count')
        qual=[q for q in T['quality_reviews'] if q['run_id'] in completed_ids and within(q['reviewed_at'])]
        claims=sum(q['sampled_claims'] for q in qual);supported=sum(q['supported_claims'] for q in qual);missed=sum(q['missed_critical_issues'] for q in qual)
        calls=[c for c in T['tool_calls'] if c['run_id'] in runmap and within(c['occurred_at'])]
        selectedcalls=[c for c in calls if f['telemetry']=='all' or (f['telemetry']=='known')==(c['cost_usd'] is not None)]
        known=[c for c in selectedcalls if c['cost_usd'] is not None]
        knowncost=sum(c['cost_usd'] for c in known) if known else None
        barriers=[b for b in T['barriers'] if at(b['examiner_id'],b['opened_at']) and instant(b['opened_at'])<=instant(cutoff)]
        openbar=[b for b in barriers if not b['resolved_at'] or instant(b['resolved_at'])>instant(cutoff)]
        feedback=[r for r in T['feedback'] if at(r['examiner_id'],r['invited_at']) and within(r['invited_at'])]
        responses=[r for r in feedback if r['responded_at'] and instant(r['responded_at'])<=instant(cutoff) and r['clarity_rating'] is not None and r['usefulness_rating'] is not None]
        positive=[r for r in responses if r['clarity_rating']>=4 and r['usefulness_rating']>=4]
        incidents=[i for i in T['incidents'] if instant(i['detected_at'])<=instant(cutoff)]
        uncontained=[i for i in incidents if i['confirmed'] and i['severity']=='high' and (not i['contained_at'] or instant(i['contained_at'])>instant(cutoff))]
        finding_categories={x['id']:x['category'] for x in T['findings']}
        resolution=resolution_episodes([e for e in events if finding_categories.get(e['finding_id'])!='normal_external_wait'],cutoff)
        closed=[e for e in resolution['closed'] if within(e['end'])]
        cards=[]
        def card(id,name,value,unit,sample,definition=None,note='',comparator='No measured agency comparator',missing='None in included fixture records',group='executive',people=None,scope='window'):
            pop=cohort if people is None else people
            suppressed=0<len(pop)<10
            cards.append({'id':id,'name':name,'value':None if suppressed else value,'unit':unit,'sample':'Withheld: fewer than 10 examiners' if suppressed else sample,'definition':definition or self.definitions.get(id,name),'note':note,'comparator':comparator,'missingness':missing,'window':f['start']+' to '+f['end'] if scope=='window' else 'As of '+f['end'],'cutoff':cutoff,'freshness':'Reporting snapshot; no live feed','provenance':'Source tables / '+scope,'metric_version':VERSION,'suppressed':suppressed,'group':group})
            if suppressed: cards[-1].update(note='Broaden the cohort to inspect evidence.',comparator='Withheld',missingness='Withheld')
        card('rollout_reach','Invited examiners',ratio(len(invited),len(cohort)),'% ',f'{len(invited)} / {len(cohort)} eligible examiners',group='adoption',scope='cutoff')
        card('access_readiness','Enabled seat coverage',ratio(len(enabled),len(cohort)),'%',f'{len(enabled)} / {len(cohort)} eligible examiners',note='Seat proxy only; approved access is not measured.',missing='Approved-access field absent',group='adoption',scope='cutoff')
        card('meaningful_weekly_adoption','Weekly meaningful adoption',None if case_filter or not lastfull else lastfull['rate'],'%', 'Not available under case filters' if case_filter else f"{lastfull['users']} / {lastfull['people']} opportunity holders; week {lastfull['week']}" if lastfull else 'No complete week',note='Latest complete Monday–Sunday week. A completed human-reviewed cycle is required.',missing=f"{sum(not o['coverage_known'] for o in opp)} opportunity rows have unknown coverage; excluded",people=oppweeks[lastfull['week']] if lastfull else set())
        card('repeat_use','Repeated workflow use',None if case_filter else ratio(len(repeat),len(repeatbase)),'%', 'Case-specific opportunity denominator unavailable' if case_filter else f'{len(repeat)} / {len(repeatbase)} examiners with ≥2 opportunity weeks',note='Two separate weeks of reviewed use, joined to observed opportunities.',people=repeatbase)
        card('competency_readiness','Observed competence',ratio(len(passed),len(assessments)),'%',f'{len(passed)} / {len(assessments)} assessed; {len(invited)} invited',note='Latest source-tracing and uncertainty assessment per examiner.',group='adoption',scope='cutoff',people=set(assessments))
        pairpeople={runmap[w['run_id']]['examiner_id'] for b,w in pairs}
        card('paired_effort_difference','Paired effort difference',ps['median'],'min',f"{ps['n']} comparable task pairs",note=f"{ps['negative']} pairs required more effort. Positive difference means less effort.",comparator='Within-pair baseline minus workflow; median of differences',group='outcomes',people=pairpeople)
        card('time_recovered','Observed paired time difference',ps['hours'],'hours',f"{ps['n']} nonoverlapping task pairs",note='Includes negative pairs. No extrapolation to all applications or salaries.',comparator='Sum of within-pair differences ÷ 60',group='outcomes',people=pairpeople)
        phase='baseline' if f['condition']=='baseline' else 'workflow'
        vals=[b['effort_minutes'] if phase=='baseline' else w['effort_minutes'] for b,w in pairs]
        card('preparation_and_review_effort',phase.title()+' active effort',median(vals),'min',f'{len(vals)} matched task observations',note='Total preparation, verification, correction and review. Components are not separately instrumented.',comparator=f"Baseline median {median([b['effort_minutes'] for b,w in pairs])}; workflow median {median([w['effort_minutes'] for b,w in pairs])} min",group='outcomes',people=pairpeople)
        qpeople={runmap[q['run_id']]['examiner_id'] for q in qual}
        card('quality','Source-supported claims',ratio(supported,claims),'%',f'{supported} / {claims} sampled claims; {len(qual)} reviews',note=f'{missed} missed critical issues in sampled reviews. Not a patent-quality score.',missing='Correction counts and population sampling weights absent',group='quality',people=qpeople)
        card('cost_per_completed_cycle','Known model cost / completed cycle',round(knowncost/len(completed),5) if knowncost is not None and completed else None,'USD',f'{len(known)} cost-covered calls / {len(calls)} calls; {len(completed)} completed cycles',note='Partial subtotal at invented scenario prices. Includes known failed-run call costs.',missing='License allocation, unreported calls, and separate retry billing unavailable',comparator='Full cost and ROI unavailable',group='cost',people={r['examiner_id'] for r in runs})
        card('token_and_step_differences','Paired token difference',tokens['median'],'tokens',f"{tokens['n']} comparable counter pairs",note='Null is not zero; baseline tokens are missing.',missing='Baseline token counters absent',group='cost',people=pairpeople)
        card('manual_effort_and_automation','Paired manual effort difference',manual['median'],'min',f"{manual['n']} task pairs",note='Matched task observations; setup drafts are not executed automation.',comparator='Within-pair baseline minus workflow',group='outcomes',people=pairpeople)
        card('operational_transition_time','Official transition time',None,'days','0 authoritative transition records',note='Review completion and reported addressed do not change official patent status.',missing='No authoritative stage-event feed',group='outcomes')
        card('resolution_time','Reported-addressed episode time',median([r['hours'] for r in closed]),'hours',f'{len(closed)} episodes with verified start',note=f"{len(resolution['pending'])} unresolved verified/reopened episodes censored at cutoff. {resolution['reopened']} reopen events.",missing=f"{resolution['without_verified_start']} reports lack prior verified start; independent resolution verification unavailable",group='outcomes',people={e['examiner_id'] for e in events})
        card('governance_satisfaction','Positive governance feedback',ratio(len(positive),len(responses)),'%',f'{len(positive)} / {len(responses)} valid respondents; {len(feedback)} invited',note='Both clarity and usefulness ≥4/5. Sentiment does not demonstrate compliance.',missing=f'{len(feedback)-len(responses)} nonresponses; selection bias possible',group='support',people={r['examiner_id'] for r in responses})
        reviewed_people={r['examiner_id'] for r in completed}
        card('reviewed_users','Examiners using the workflow',len(reviewed_people),'people',f'{len(cohort)} pilot examiners in the selected cohort',definition='Distinct examiners with at least one completed human-reviewed cycle in the selected window.',note='Observed workflow use; not an organization-wide usage estimate.')
        card('reviewed_applications','Applications reviewed',len({r['application_id'] for r in completed}),'applications',f'{len(apps)} assigned applications in the selected cohort',definition='Distinct applications with a completed human-reviewed cycle in the window.',note='This is not the number of patent approvals.')
        card('not_yet_adopted','Not yet repeat adopters',None if case_filter else ratio(len(repeatbase-repeat),len(repeatbase)),'%',f'{len(repeatbase-repeat)} / {len(repeatbase)} eligible opportunity holders' if not case_filter else 'Case-specific denominator unavailable',definition='Eligible enabled examiners with at least two observed opportunity weeks who have not completed reviewed cycles in two such weeks, divided by that same opportunity cohort.',note='Complement of repeat use; may include first-time users.',people=repeatbase,group='adoption')
        first_times={}
        for r in completed:
            eid=r['examiner_id'];first_times[eid]=min(first_times.get(eid,r['completed_at']),r['completed_at'])
        days_to_use=[(instant(t)-instant(self.people[eid]['invited_at'])).total_seconds()/86400 for eid,t in first_times.items() if self.people[eid]['invited_at'] and instant(t)>=instant(self.people[eid]['invited_at'])]
        card('time_to_use','Invitation to reviewed use',median(days_to_use),'days',f'{len(days_to_use)} examiners with a reviewed cycle in this window',definition='Median elapsed days from invitation to the first observed reviewed completion within the selected reporting window. Nonusers are excluded, not assigned zero.',note='Time to first observed use, not a forecast for full adoption; shorter windows may miss earlier use.',people=set(first_times),group='adoption')
        # Privacy uses distinct people, not task counts. Case slices also require a ten-person population.
        privacy_people={r['examiner_id'] for r in runs} if case_filter else cohort
        suppress=0<len(privacy_people)<10 or (case_filter and not privacy_people)
        if suppress:
            for c in cards:c.update(value=None,sample='Withheld: selected cohort below privacy threshold',note='Broaden the selected cohort.',comparator='Withheld',missingness='Withheld',suppressed=True)
        heat=[]
        for u in self.options()['units']:
            ids={eid for eid in cohort if self.member(eid,cutoff,u['id'])}; base=repeatbase&ids
            if ids:heat.append({'unit':u['label'],'people':len(ids),'enabled':len(enabled&ids),'repeat':ratio(len(repeat&ids),len(base)),'repeat_base':len(base),'assessed':len(set(assessments)&ids),'passed':len(passed&ids),'open_barriers':sum(b['examiner_id'] in ids for b in openbar)})
        # Additional protection for smaller metric-specific denominators.
        heat=safe_breakdown(heat)
        if case_filter or any(0<r['repeat_base']<10 or 0<r['assessed']<10 for r in heat):heat=[]
        qualifying=sum(r['repeat'] is not None and r['repeat']>=70 for r in heat)
        card('groups_adopted','Groups at adoption target',qualifying if heat and not suppress else None,'groups',f'{qualifying} / {len(heat)} reportable examination groups' if heat and not suppress else 'Group breakdown unavailable',definition='Count of reportable Technology Center / CRU cohorts at or above the illustrative 70% repeat-use target.',note='Examination groups, not geographic offices. This is a measurement target, not approval to expand.',comparator='Target: ≥70% repeated reviewed use',group='adoption')
        if suppress:cards[-1].update(value=None,sample='Withheld: selected cohort below privacy threshold',suppressed=True)
        stage_names=[('intake','Docket & intake'),('claims','Understand claims'),('search','Search & verify art'),('assess','Assess & act'),('respond','Respond & reassess'),('allow','Allow & sign'),('issue','Issue patent')]
        utility_apps={a for a in apps if any(active(x,cutoff) and x['examiner_id'] in cohort and not any(active(m,cutoff) and m['unit_id'] in {DATASET+':UNIT:6',DATASET+':UNIT:9'} for m in self.members[x['examiner_id']]) for x in self.assignments[a])}
        journey=[]
        for key,label in stage_names:
            ids={a for a in utility_apps if self.apps[a]['current_stage']==key}
            owners={x['examiner_id'] for a in ids for x in self.assignments[a] if active(x,cutoff) and x['examiner_id'] in cohort}
            reviewed={r['application_id'] for r in completed if r['application_id'] in ids}
            # Restrict numerator to the same current-assignment owner population.
            users={r['examiner_id'] for r in completed if r['application_id'] in ids and r['examiner_id'] in owners}
            journey.append({'key':key,'label':label,'people':len(owners),'applications':len(ids),'reviewed_applications':len(reviewed),'reviewed_users':len(users),'coverage':ratio(len(users),len(owners))})
        journey=[] if suppress else safe_breakdown(journey)
        histogram=[]
        for label,lo,hi in [('More than 10 min extra',-1e9,-10),('0–10 min extra',-10,0),('0–10 min less',0,10),('10–20 min less',10,20),('20+ min less',20,1e9)]:
            pts=[(b,w) for b,w in pairs if lo<=b['effort_minutes']-w['effort_minutes']<hi]
            histogram.append({'label':label,'count':len(pts),'people':len({runmap[w['run_id']]['examiner_id'] for b,w in pts})})
        histogram=safe_breakdown(histogram)
        barriersout=[]
        for cat in sorted({b['category'] for b in barriers}):
            subset=[b for b in barriers if b['category']==cat];people={b['examiner_id'] for b in subset}
            barriersout.append({'category':cat,'people':len(people),'opened':len(subset),'open':sum(b in openbar for b in subset),'resolved':sum(b not in openbar for b in subset)})
        barriersout=safe_breakdown(barriersout)
        weeks=safe_breakdown(trend) if not case_filter else []
        # Organization incident register cannot be attributed to units: never filter it by cohort.
        incidentout=[{k:i[k] for k in ['id','severity','confirmed','unauthorized_disclosure','detected_at','contained_at','source_coverage_known']} for i in incidents]
        gates=[dict(g,owner_role=g['owner_role'].replace('proposed ','').title(),evidence_refs=g['evidence_refs'].replace('synthetic_',''),conditions='Requires accountable owners to review quality, incident and training evidence; no approval is granted automatically.') for g in T['governance_decisions'] if instant(g['decision_at'])<=instant(cutoff)]
        support={'open':len(openbar),'resolved':len(barriers)-len(openbar),'median_open_days':median([(instant(cutoff)-instant(b['opened_at'])).total_seconds()/86400 for b in openbar]),'office_hours':len({t['examiner_id'] for t in training if t['activity_type']=='office_hours'}),'invited_feedback':len(feedback),'responses':len(responses),'response_rate':ratio(len(responses),len(feedback))}
        costs={'known_usd':round(knowncost,5) if knowncost is not None else None,'covered_calls':sum(c['cost_usd'] is not None for c in calls),'calls':len(calls),'retry_attempts':sum(c['retry_count'] for c in calls),'stops':dict(collections.Counter(c['stop_reason'] or 'no stop recorded' for c in calls)),'median_latency_ms':median([c['latency_ms'] for c in calls]),'failed_runs':sum(not r['completed_at'] for r in runs),'completed':len(completed),'license_cost':None,'paired_steps':steps['median'],'paired_steps_n':steps['n']}
        funnel=[{'label':label,'count':len(ids)} for label,ids in [('Eligible',cohort),('Invited',invited),('Enabled seat',enabled),('Assessed',set(assessments)),('Passed assessment',passed),('Reviewed use',{r['examiner_id'] for r in completed}),('Repeated use',repeat)]]
        health={'opportunity_rows':len(opp),'unknown_opportunity_rows':sum(not o['coverage_known'] for o in opp),'run_count':len(runs),'reviewed_cycles':len(completed),'pairs':len(pairs),'negative_pairs':ps['negative'],'quality_reviews':len(qual),'missed_critical':missed,'resolution_pending':len(resolution['pending']),'resolution_reopened':resolution['reopened'],'resolution_pending_age_bands':{'0–7 days':sum(r['age_days']<=7 for r in resolution['pending']),'8–30 days':sum(7<r['age_days']<=30 for r in resolution['pending']),'31+ days':sum(r['age_days']>30 for r in resolution['pending'])},'events':sum(within(e['occurred_at']) for e in events),'suppressed':suppress,'privacy_threshold':10,'hash_verified':True}
        if suppress:
            heat=[];histogram=[];barriersout=[];weeks=[];funnel=[];support={};costs={};health={'suppressed':True,'privacy_threshold':10,'hash_verified':True}
        # Ancillary summaries require metric-specific populations, not merely overall eligibility.
        if len({r['examiner_id'] for r in runs})<10:costs={}
        if len({b['examiner_id'] for b in barriers})<10:support={}
        return {'title':'Patent Workflow Adoption Monitor','synthetic':True,'dataset_id':DATASET,'metric_version':VERSION,'filters':f,'cutoff':cutoff,'options':self.options(),'cards':cards,'journey':journey,'weekly':weeks,'units':heat,'effort_distribution':histogram,'barriers':barriersout,'funnel':funnel if not case_filter else [],'support':support,'costs':costs,'health':health,'incidents':incidentout,'gates':gates,'rollout':self.rollout(cutoff),'org_reference':self.org_reference,'display_dataset':'Patent adoption / October 2026','safety_pause':bool(uncontained),'scope':{'eligible':None if suppress else len(cohort),'applications':None if suppress else len(apps),'case_filters':case_filter,'note':'People measures use eligible examiner cohorts; case filters make opportunity-adjusted adoption unavailable. Condition selects effort display only. Telemetry selects cost subtotal only. Stage is current snapshot, not historical stage.'},'limitations':['Rates and allocations follow the rollout scenario assumptions.','Enabled seats are a proxy; approved access is not recorded.','No authoritative patent-transition or license-cost feed.','No real identities, agency systems, running agents or schedules are connected.','Privacy suppression is a demonstration safeguard, not protection against repeated-query reconstruction.','Historical eligibility and experience changes are not present in this fixture.']}

def export_csv(report):
    out=io.StringIO();w=csv.writer(out)
    w.writerow(['dataset_id','data_basis','filters','metric_id','name','value','unit','sample','definition','note','comparator','missingness','window','cutoff','provenance','freshness','metric_version','suppressed','organization_access_target','employee_access_target','contractor_access_target','access_scope'])
    for c in report['cards']:
        w.writerow([report['dataset_id'],'Illustrative scenario',json.dumps(report['filters'],sort_keys=True),c['id'],c['name'],c['value'],c['unit'],c['sample'],c['definition'],c['note'],c['comparator'],c['missingness'],c['window'],c['cutoff'],c['provenance'],c['freshness'],c['metric_version'],c['suppressed'],report['rollout']['total_access_target'],report['rollout']['employees'],report['rollout']['contractors_in_scope'],report['rollout']['scope']])
    return out.getvalue()

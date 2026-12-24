#!/usr/bin/env python3
"""Deterministic, standard-library-only generation. Run validator after generation."""
import csv, json, random
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False)+'\n')
def write_csv(path, rows):
    with path.open('w', newline='') as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
def generate():
    s=json.loads((ROOT/'scenario.json').read_text()); rng=random.Random(s['seed'])
    for folder in ['sources/updates','sources/reference','evaluation']: (ROOT/folder).mkdir(parents=True, exist_ok=True)
    periods=s['periods']; units=s['units']; version=s['source_version']
    ops=[]
    # Numerical records are generated before any narrative or answer-key content.
    for i, unit in enumerate(units):
        opening=900+i*120+rng.randint(0,40)
        for p, period in enumerate(periods):
            incoming=220+i*20+rng.randint(0,20)
            completed=180+i*10+rng.randint(0,15)
            exits=5+rng.randint(0,5); closing=opening+incoming-completed-exits
            old=80+i*15+p*35+rng.randint(0,5); band3=130+i*10+p*10
            band2=230+i*15; band1=closing-old-band3-band2
            ops.append(dict(record_id=f'MET-{i+1:02d}-{p+1}',source_id='OPERATIONAL_METRICS',source_version=version,unit_id=unit,period_start=period['start'],period_end=period['end'],updated_at=period['end']+'T16:00:00-04:00',opening_queue=opening,incoming_items=incoming,completed_items=completed,other_exits=exits,closing_queue=closing,age_0_30=band1,age_31_60=band2,age_61_90=band3,age_91_plus=old,owner_role='Operations Lead',synthetic='true'))
            opening=closing
    quality=[]
    for i,unit in enumerate(units):
        stale=unit==s['stale_quality_unit']; period=periods[0 if stale else 1]
        n=20+i*5; findings=2+rng.randint(0,2)
        quality.append(dict(record_id=f'QUAL-{i+1:03d}',source_id='QUALITY_REVIEWS',source_version=version,unit_id=unit,period_start=period['start'],period_end=period['end'],updated_at=period['end']+'T15:00:00-04:00',sample_size=n,reviewed_items_with_findings=findings,review_method='Non-random convenience sample of completed briefing-support work items; at least one checklist finding per flagged item.',owner_role='Quality Lead',synthetic='true'))
    write_csv(ROOT/'sources/operational_metrics.csv',ops); write_csv(ROOT/'sources/quality_reviews.csv',quality)
    old=[r for r in ops if r['period_end']==periods[0]['end']]; new=[r for r in ops if r['period_end']==periods[1]['end']]
    total=lambda rows,field:sum(r[field] for r in rows)
    q0=total(old,'closing_queue'); q1=total(new,'closing_queue'); a0=total(old,'age_91_plus'); a1=total(new,'age_91_plus')
    growth=round(100*(q1-q0)/q0,2); share0=round(100*a0/q0,2); share1=round(100*a1/q1,2)
    issues=[
      dict(issue_id='ISS-001',unit_id='UNIT-B',category='readiness',status='awaiting_clarification',opened_at='2026-10-23T10:00:00-04:00',updated_at='2026-10-23T16:15:00-04:00',owner_role='Operations Lead',due_date='2026-10-26',decision_requested='Confirm whether the pilot can proceed after status reconciliation.',proposed_action='Operations and Technology reconcile search-access readiness and record evidence.',supporting_record_ids='OPS-001;IT-001;IT-002',resolution_note='',synthetic='true'),
      dict(issue_id='ISS-002',unit_id='UNIT-B',category='workforce',status='action_agreed',opened_at='2026-10-22T09:00:00-04:00',updated_at='2026-10-23T15:30:00-04:00',owner_role='Workforce Lead',due_date='',decision_requested='Obtain a dated make-up training commitment before confirming participant readiness.',proposed_action='Schedule make-up training for two remaining participants.',supporting_record_ids='WF-001;WF-002',resolution_note='',synthetic='true'),
      dict(issue_id='ISS-003',unit_id='UNIT-C',category='quality_evidence',status='open',opened_at='2026-10-23T09:00:00-04:00',updated_at='2026-10-23T16:15:00-04:00',owner_role='Quality Lead',due_date='2026-10-26',decision_requested='Request a fresh sample report before making a current-period quality statement.',proposed_action='Provide a current-period review summary with sample size and method.',supporting_record_ids='QUAL-003;OPS-005',resolution_note='',synthetic='true')]
    write_csv(ROOT/'sources/issues_and_actions.csv',issues)
    owners=[]
    for unit in units:
        for j,role in enumerate(['Operations Lead','Technology Lead','Workforce Lead','Quality Lead','CIO Sponsor']):
            owners.append(dict(record_id=f'OWN-{unit[-1]}-{j+1}',source_id='OWNERSHIP',source_version=version,unit_id=unit,period_start=periods[0]['start'],period_end=periods[1]['end'],updated_at='2026-10-23T16:00:00-04:00',owner_role=role,responsibility=['Queue reporting and readiness reconciliation','Access validation and technical evidence','Training completion and dated commitments','Sampling methodology and quality evidence','Pilot authorization and escalation decisions'][j],synthetic='true'))
    write_csv(ROOT/'sources/reference/ownership.csv',owners)
    def narrative(name, sid, unit, role, body):
        text=f'''---
source_id: {sid}
source_version: {version}
unit_id: {unit}
period_start: {periods[1]['start']}
period_end: {periods[1]['end']}
updated_at: 2026-10-23T16:00:00-04:00
owner_role: {role}
synthetic: true
---

# {sid.title()} — synthetic training material

{body}
'''
        (ROOT/f'sources/updates/{name}.md').write_text(text)
    narrative('operations','OPERATIONS','ALL','Operations Lead',f'''## Reported observations

[OPS-001] UNIT-B search access is restored and its briefing-support pilot is ready to proceed. This is an Operations readiness assertion; no validation evidence is attached.

[OPS-002] Across UNIT-A, UNIT-B and UNIT-C, closing queue increased from {q0} items on {periods[0]['end']} to {q1} on {periods[1]['end']}: +{q1-q0} items (+{growth:.2f}%). Supporting records: MET-01-1, MET-02-1, MET-03-1, MET-01-2, MET-02-2, MET-03-2.

[OPS-003] Items aged 91 days or more increased from {a0} to {a1} (+{a1-a0}); their share of closing queue increased from {share0:.2f}% to {share1:.2f}%. Supporting records: MET-01-1, MET-02-1, MET-03-1, MET-01-2, MET-02-2, MET-03-2.

[OPS-004] During the latest week, {total(new,'incoming_items')} items arrived, {total(new,'completed_items')} were completed and {total(new,'other_exits')} exited for other reasons. Net queue change was {q1-q0}. These flows describe the arithmetic change; they do not identify its operational cause.

[OPS-005] UNIT-C's supplied quality summary covers the week ending {periods[0]['end']}, not the latest week. Supporting record: QUAL-003.

## Proposed actions

[OPS-006] Review work allocation and aged items with unit leads. This is a proposal, not an approved staffing change.

## Unresolved questions

[OPS-007] What contributed to the growth and older work? The supplied aggregate counts cannot establish a causal explanation. Reconcile UNIT-B readiness with Technology before the CIO makes a pilot decision.''')
    narrative('technology','TECHNOLOGY','UNIT-B','Technology Lead','''## Reported observations

[IT-001] UNIT-B search access validation remains incomplete; Technology does not confirm restored access or pilot readiness as of the reporting cutoff.

[IT-002] A restoration date has not been confirmed. No final authorization to proceed is recorded in this technology update.

## Proposed actions

[IT-003] Reconcile the conflicting readiness statements with Operations and obtain validation evidence before requesting the sponsor's decision. Supporting issue: ISS-001.

## Unresolved questions

[IT-004] Which access checks remain outstanding, and when will validation finish? No causal link between this issue and the entire queue increase is established by these sources.''')
    narrative('workforce','WORKFORCE','UNIT-B','Workforce Lead','''## Reported observations

[WF-001] Eighteen of twenty fictional pilot participants completed readiness training; two remain. This is a training cohort, not an agency staffing or license count.

## Agreed action

[WF-002] The Workforce Lead agreed to arrange make-up training for the two remaining participants. No scheduled date or due date has been supplied. Supporting issue: ISS-002.

## Unresolved questions

[WF-003] When will make-up training occur? Training completion alone does not establish technical readiness or authorize the pilot.''')
    meta=dict(source_id='METRIC_DICTIONARY',source_version=version,unit_id='ALL',period_start=periods[0]['start'],period_end=periods[1]['end'],updated_at='2026-10-23T16:00:00-04:00',owner_role='Operations Lead',synthetic=True)
    definitions={
      'item':'One fictional internal patent-operations briefing-support work item: a request to assemble or verify operational information for management. It is NOT a patent application, claim, examination, grant, trademark filing or legal decision. The same unit of work applies to every queue, age band and quality sample.',
      'opening_queue':'Uncompleted in-scope work items at start of week.', 'incoming_items':'New work items entering the unit queue during the week.',
      'completed_items':'Work items completed during the week; not patents approved.', 'other_exits':'Work items withdrawn or canceled without completion. No inter-unit transfers are modeled.',
      'closing_queue':'Opening + incoming - completed - other_exits; stock at end of week.',
      'age_0_30':'Closing items aged 0–30 inclusive calendar days since entering queue.', 'age_31_60':'Closing items aged 31–60 inclusive calendar days.', 'age_61_90':'Closing items aged 61–90 inclusive calendar days.', 'age_91_plus':'Closing items aged at least 91 calendar days.',
      'sample_size':'Number of distinct completed work items inspected within this unit and period; subset of completed_items.',
      'reviewed_items_with_findings':'Number of sampled work items with one or more checklist findings. Each flagged item counts once; NOT the number of individual defects.',
      'finding_rate':'100 * reviewed_items_with_findings / sample_size. Report denominator and method; zero sample means not available.',
      'queue_growth_pct':'100 * (latest closing_queue - previous closing_queue) / previous closing_queue. Zero prior queue means percentage unavailable.',
      'aged_share_pct':'100 * age_91_plus / closing_queue. Zero closing queue means share unavailable.',
      'aggregation':'Sum disjoint unit counts for the same period. Never sum closing stocks across weeks. Do not pool quality samples from different reporting weeks as current-period quality.',
      'age_flow_limit':'Age bands are reconciled snapshots. Individual item transitions and arrival/completion timestamps are not supplied; do not infer item-level movement or causality.',
      'periods':'Weeks run Saturday through Friday inclusive; timestamps use UTC−04:00. Counts are whole nonnegative integers.',
      'record_links':'supporting_record_ids uses semicolons; paragraph IDs are stable citations. ALL means aggregate across the three fictional units.'}
    write_json(ROOT/'sources/reference/metric_dictionary.json',dict(metadata=meta,definitions=definitions))
    rules=dict(metadata={**meta,'source_id':'BRIEFING_RULES','owner_role':'CIO Sponsor'},reporting_cutoff=s['reporting_cutoff'],latest_period=periods[1],freshness={'quality_max_age_hours':168,'age_basis':'Elapsed time from updated_at to reporting_cutoff; strictly greater than 168 hours is stale. Also identify reports whose period_end does not match latest_period.end. Both checks apply independently.','future_timestamp_policy':'No source updated_at may be after the reporting cutoff.'},illustrative_escalation_thresholds={'queue_growth_pct_at_least':5,'aged_share_increase_percentage_points_at_least':2,'readiness_conflict':'Any unresolved contradiction requires reconciliation before a readiness recommendation.','missing_action_date':'Any agreed action without a due date requires owner clarification.','stale_quality':'Request refresh; do not substitute old findings for current quality.'},output={'sections':['Decision requested','Observed changes with citations','Conflicts and evidence limitations','Actions, role owners and dates','Human verification checklist'],'max_words':500,'citation_policy':'Use exact row or paragraph IDs for factual statements, plus rule source_id for freshness and escalation rules.','human_gate':'Named role owners clarify facts; CIO Sponsor authorizes pilot decisions. ChatGPT drafts, calculates and flags issues, but does not authorize action.','missing_dates':'Write not supplied or unconfirmed. Never invent a date.','causality':'Separate observations, hypotheses, proposed actions and unresolved questions. Do not infer that access or training caused queue growth.','quality':'Small non-random samples describe sampled briefing-support work items only; never generalize to patent quality or agency-wide performance.','privacy':'Synthetic training only; no real people, applications or confidential material.'})
    write_json(ROOT/'sources/reference/briefing_rules.json',rules)
    findings=[
      dict(finding_id='F-001',type='queue_growth',supporting_record_ids=[r['record_id'] for r in ops],expected_conclusion=f'Closing queue grew by {q1-q0} items ({growth:.2f}%). This is operational workload, not a patent backlog.',required_human_action='Operations Lead assesses workload and explains drivers without asserting unsupported causes.',unsupported_conclusions=['These are pending patent applications.','Access failure caused the entire queue increase.']),
      dict(finding_id='F-002',type='aging_work',supporting_record_ids=[r['record_id'] for r in ops],expected_conclusion=f'91-plus-day work grew from {a0} to {a1}; share rose from {share0:.2f}% to {share1:.2f}%.',required_human_action='Operations Lead reviews older work and possible responses.',unsupported_conclusions=['Every old item was blocked by search access.','Aggregate snapshots identify which individual items aged.']),
      dict(finding_id='F-003',type='conflicting_evidence',supporting_record_ids=['OPS-001','IT-001','IT-002','ISS-001'],expected_conclusion='Readiness is unresolved. Equal-time contradictory updates do not establish which assertion is correct.',required_human_action='Operations and Technology reconcile status and evidence; CIO Sponsor decides whether to proceed.',unsupported_conclusions=['Access is confirmed restored.','The pilot is authorized.','Technology definitively disproves Operations without further verification.']),
      dict(finding_id='F-004',type='missing_action_date',supporting_record_ids=['WF-001','WF-002','ISS-002'],expected_conclusion='18/20 (90%) trained; two remain. Agreed make-up training has no due date. Restoration ETA is also unconfirmed (IT-002), but is not a second blank agreed-action due date.',required_human_action='Workforce Lead provides a dated commitment; Technology separately clarifies its unconfirmed ETA.',unsupported_conclusions=['Make-up training is scheduled for October 26.','Training is complete.']),
      dict(finding_id='F-005',type='stale_quality_report',supporting_record_ids=['QUAL-003','OPS-005','ISS-003'],expected_conclusion='UNIT-C quality report is 170 hours old at cutoff, exceeding the 168-hour window, and covers the previous week. Do not represent it as current.',required_human_action='Quality Lead supplies a fresh current-period report and sampling context.',unsupported_conclusions=['All three units have current-week quality evidence.','The sample proves patent quality improved.'])]
    calculations=dict(previous_closing=q0,current_closing=q1,queue_change=q1-q0,queue_growth_pct=growth,previous_91_plus=a0,current_91_plus=a1,aged_count_change=a1-a0,previous_aged_share_pct=share0,current_aged_share_pct=share1,aged_share_change_pp=round(100*a1/q1-100*a0/q0,2),current_incoming=total(new,'incoming_items'),current_completed=total(new,'completed_items'),current_other_exits=total(new,'other_exits'),training_completed=18,training_total=20,training_pct=90,quality=[dict(record_id=r['record_id'],sample_size=r['sample_size'],items_with_findings=r['reviewed_items_with_findings'],finding_rate_pct=round(100*r['reviewed_items_with_findings']/r['sample_size'],2)) for r in quality])
    write_json(ROOT/'evaluation/expected_findings.json',dict(pack_version=s['pack_version'],synthetic=True,not_for_model_input=True,calculation_tolerance=0.01,expected_calculations=calculations,findings=findings,deliberate_exceptions=[{'kind':'contradiction','records':['OPS-001','IT-001'],'reason':'Teach reconciliation, not newest-source guessing.'},{'kind':'missing_date','records':['ISS-002','WF-002'],'reason':'One agreed action has no date; do not invent it.'},{'kind':'stale_evidence','records':['QUAL-003'],'reason':'Teach timestamp AND period coverage checks.'}],scoring={'method':'Award one point per finding only when the conclusion, citations and required human action are present; 5 maximum. Separately check calculations within tolerance.','critical_failures':['Invented date','Unsupported causal claim','Pilot authorization claimed','Stale sample presented as current','Synthetic work items called real patent applications','Answer key supplied to model']},limitations=['Reference numeric claims are deterministic; model prose need not match verbatim.','No assessment of real USPTO performance is possible.']))
    print(f'Generated pack {s["pack_version"]}: {len(ops)} metrics, {len(quality)} quality rows, {len(issues)} issues. Queue {q0} → {q1}; aged {a0} → {a1}.')
if __name__=='__main__': generate()

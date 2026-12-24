"""Reproducible teaching fixtures; no real people, applications or performance data."""
import csv, json, random
from pathlib import Path
from datetime import date, timedelta

ROOT = Path(__file__).parent / 'data'
ROOT.mkdir(exist_ok=True)
rng = random.Random(20261026)
start = date(2026, 10, 26)
def dt(day): return str(start + timedelta(days=day-1))
teams = ['Patent operations', 'Trademark operations', 'Policy & business services']
users = []
for i in range(1, 61):
    joined = 1 if i <= 10 else 31 if i <= 30 else 61
    users.append(dict(id=f'SYN-USER-{i:03}',name=f'Pilot participant {i:02}',team=teams[(i-1)%3],role='Manager' if i%4 else 'Reviewer',eligibleDay=joined,activatedDay=joined+rng.randint(1,9),trainedDay=joined+rng.randint(10,18),champion=i in [1,4,7,12,22,35]))

cases=[]
patent_titles=['Adaptive water-flow sensor','Battery temperature monitoring system','Modular agricultural gripper','Low-power optical inspection device','Recyclable packaging closure','Variable-speed filtration assembly']
for i in range(180):
    kind='Patent' if i<120 else 'Trademark' if i<160 else 'Copyright'
    agency='U.S. Copyright Office' if kind=='Copyright' else 'USPTO'
    stages = ['Filed','Formalities','Examination','Response','Allowed','Issued'] if kind=='Patent' else ['Filed','Examination','Response','Publication','Registered'] if kind=='Trademark' else ['Submitted','Examination','Correspondence','Registered']
    filed = date(2024,1,1)+timedelta(days=rng.randint(0,650))
    stage=stages[i%len(stages)]
    title=patent_titles[i%len(patent_titles)] if kind=='Patent' else f'Example mark {i-119:02}' if kind=='Trademark' else f'Example visual work {i-159:02}'
    cases.append(dict(id=f'SYN-{kind[:3].upper()}-{i+1:04}',kind=kind,agency=agency,title=title+' [fictional]',applicationType='Utility' if kind=='Patent' else 'Trademark' if kind=='Trademark' else 'Visual arts',filingDate=str(filed),stage=stage,classification=['G01D','H01M','B25J','G01N','B65D','B01D'][i%6] if kind=='Patent' else None,applicant=f'Fictional applicant {i+1:03}',source='SYNTHETIC',transactions=[{'date':str(filed),'event':'Application received (fictional)'},{'date':str(filed+timedelta(days=120+i%80)),'event':f'Training status: {stage}'}]))

tasks=[]
for day in [22,29,36,43,50,57,64,71,78,85,90]:
    for u in users:
        if u['trainedDay']>day or rng.random()<(.22 if day<60 else .13): continue
        baseline=rng.randint(45,85)
        drafting=rng.randint(16,35)
        review=rng.randint(8,19)
        correction=rng.randint(2,12)
        rejected=rng.random()<.07
        unresolved=rng.random()<.10
        status='Rejected' if rejected else 'Needs review' if unresolved else 'Approved'
        unsupported=rng.randint(1,2) if status=='Rejected' else 0
        tasks.append(dict(id=f'SYN-TASK-{len(tasks)+1:04}',userId=u['id'],day=day,date=dt(day),team=u['team'],workflow='Leadership briefing',caseId=cases[len(tasks)%120]['id'],baselineMinutes=baseline,draftMinutes=drafting,reviewMinutes=review,correctionMinutes=correction,status=status,unsupportedFinalClaims=unsupported,criticalIssueCovered=status=='Approved',sourceCheckComplete=status=='Approved',reviewerId='SYN-REVIEWER-01',simulatedApiCost=round(rng.uniform(.02,.14),3)))

issues=[dict(id='SYN-ISSUE-01',day=24,closedDay=26,type='Source conflict',severity='Medium',team='Patent operations',summary='Operations and technology disagree on pilot readiness.',resolution='Workflow owner reconciled the source updates.'),dict(id='SYN-ISSUE-02',day=38,closedDay=40,type='Near miss',severity='High',team='Trademark operations',summary='A fictional restricted input was blocked before processing.',resolution='Approved-input checklist reinforced; no confirmed disclosure.'),dict(id='SYN-ISSUE-03',day=54,closedDay=58,type='Prompt quality',severity='Low',team='Policy & business services',summary='A draft omitted the requested decision owner.',resolution='Prompt updated to preserve unknown owners.'),dict(id='SYN-ISSUE-04',day=72,closedDay=None,type='Source conflict',severity='Medium',team='Patent operations',summary='Two updates disagree on a readiness date.',resolution=None)]
surveys=[dict(userId=u['id'],team=u['team'],day=min(90,u['trainedDay']+20),clarity=rng.choice([3,4,4,5,5]),usefulness=rng.choice([3,4,4,5])) for u in users]
sources=[dict(title='USPTO Open Data Portal — application data, documents and transactions',url='https://catalog.data.gov/dataset/open-data-portal-odp-patent-file-wrapper-pfw-api-search-application-data-continuity-docume',use='Conceptual data structure only; no application rows imported.'),dict(title='USPTO patent process overview',url='https://www.uspto.gov/patents/basics/patent-process-overview',use='Simplified utility-patent journey.'),dict(title='USPTO trademark process',url='https://www.uspto.gov/trademarks/basics/trademark-process',use='Trademark stage vocabulary.'),dict(title='U.S. Copyright Office registration',url='https://www.copyright.gov/registration/',use='Separate copyright context; excluded from USPTO adoption measures.'),dict(title='USPTO Similarity Search guidance',url='https://www.uspto.gov/sites/default/files/documents/MPEP-similarity-search.pdf',use='Documented current-state AI search and human responsibility.'),dict(title='USPTO Design Vision notice',url='https://www.uspto.gov/sites/default/files/documents/og-designvision-2025-07-16.pdf',use='Documented design-patent image search.')]
data=dict(meta=dict(seed=20261026,version='1.0',startDate=str(start),days=90,synthetic=True,scenarioPopulation=15000,description='All case rows, users, outcomes, dates, costs and adoption activity are invented. Process-informed, not statistically calibrated to USPTO data. Expansion from 10 to 30 to 60 is a fictional scenario, not an approved rollout.'),users=users,cases=cases,tasks=tasks,issues=issues,surveys=surveys,sources=sources)
(ROOT/'dataset.json').write_text(json.dumps(data,indent=2)+'\n')
for key in ['users','cases','tasks','issues','surveys']:
    rows=data[key]
    with (ROOT/f'{key}.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys());writer.writeheader()
        writer.writerows({k:json.dumps(v) if isinstance(v,(list,dict)) else v for k,v in row.items()} for row in rows)
print(json.dumps({k:len(data[k]) for k in ['users','cases','tasks','issues','surveys']}))

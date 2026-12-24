"""Validate fixture integrity and emit reproducible KPI calculation checks."""
import argparse, datetime as dt, hashlib, json, sqlite3, statistics
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('directory');a=p.parse_args();root=Path(a.directory);m=json.loads((root/'manifest.json').read_text());db=sqlite3.connect(root/'synthetic_adoption.sqlite');db.row_factory=sqlite3.Row
assert m['synthetic'] is True
for name,digest in m['sha256'].items():assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,('hash mismatch',name)
assert not list(db.execute('PRAGMA foreign_key_check'))
for t,n in m['counts'].items():assert db.execute('SELECT count(*) FROM '+t).fetchone()[0]==n
assert m['counts']['examiners']==m['config']['examiners'];assert m['counts']['applications']==m['config']['applications']
for r in db.execute('SELECT * FROM runs'):
 assert r['completed_at'] is None or r['started_at']<=r['completed_at']<=m['cutoff']
 assert (r['completed_at'] is None)==(r['effort_minutes'] is None)
 assert r['effort_minutes'] is None or r['effort_minutes']>=0
for r in db.execute('SELECT * FROM workflow_events'):assert r['occurred_at']<=r['recorded_at']<=m['cutoff']
assert not db.execute('SELECT 1 FROM runs r JOIN snapshots s ON r.snapshot_id=s.id WHERE r.application_id<>s.application_id LIMIT 1').fetchone()
assert not db.execute('SELECT 1 FROM finding_evidence e JOIN findings f ON e.finding_id=f.id JOIN source_records s ON e.record_id=s.id WHERE f.application_id<>s.application_id LIMIT 1').fetchone()
assert not db.execute('SELECT 1 FROM finding_evidence e JOIN findings f ON e.finding_id=f.id LEFT JOIN snapshot_members s ON s.snapshot_id=f.snapshot_id AND s.record_id=e.record_id WHERE s.record_id IS NULL LIMIT 1').fetchone()
assert not db.execute('SELECT 1 FROM source_records s JOIN snapshot_members m ON s.id=m.record_id JOIN snapshots n ON n.id=m.snapshot_id WHERE s.created_at>n.cutoff LIMIT 1').fetchone()
assert db.execute('SELECT count(*) FROM measurements WHERE token_count IS NULL').fetchone()[0]>0
pairs=list(db.execute("SELECT b.effort_minutes AS baseline,w.effort_minutes AS workflow FROM measurements b JOIN measurements w ON b.pair_id=w.pair_id AND b.dataset_id=w.dataset_id WHERE b.phase='baseline' AND w.phase='workflow' AND b.scope=w.scope AND b.application_id=w.application_id"))
diffs=[r['baseline']-r['workflow'] for r in pairs];assert any(v>0 for v in diffs) and any(v<0 for v in diffs)
assert db.execute("SELECT count(*) FROM workflow_events WHERE event_type='finding_reopened'").fetchone()[0]>0
assert db.execute('SELECT count(*) FROM barriers WHERE resolved_at IS NULL').fetchone()[0]>0
assert db.execute('SELECT count(*) FROM incidents WHERE contained_at IS NULL').fetchone()[0]>0
completed=db.execute('SELECT count(*) FROM runs WHERE completed_at IS NOT NULL').fetchone()[0]
licensed=db.execute('SELECT count(DISTINCT examiner_id) FROM licenses WHERE enabled=1 AND revoked_at IS NULL').fetchone()[0]
repeat=db.execute("SELECT count(*) FROM (SELECT examiner_id FROM runs WHERE completed_at IS NOT NULL GROUP BY examiner_id HAVING count(DISTINCT strftime('%Y-%W',started_at))>=2)").fetchone()[0]
q=db.execute('SELECT sum(supported_claims),sum(sampled_claims),sum(missed_critical_issues) FROM quality_reviews').fetchone()
assert q[0]<=q[1]
metrics={'synthetic':True,'calculation_version':'1.0.0','cutoff':m['cutoff'],'examiners':m['counts']['examiners'],'applications':m['counts']['applications'],'enabled_license_holders_at_cutoff':licensed,'completed_cycles':completed,'repeat_users_two_observed_weeks_count':repeat,'paired_effort_n':len(pairs),'median_paired_effort_difference_minutes':round(statistics.median(diffs),3),'observed_paired_hours_difference':round(sum(diffs)/60,3),'negative_effort_pairs':sum(v<0 for v in diffs),'supported_claims_in_sample':q[0],'sampled_claims':q[1],'missed_critical_issues':q[2],'note':'Engineering fixture arithmetic only. Counts are not evidence of agency adoption or causal impact. Repeat user count is not a rate without opportunity adjusted denominator.'}
(root/'kpi_checks.json').write_text(json.dumps(metrics,indent=2));report={'status':'passed','checks':['file hashes','row counts','foreign keys','timestamp order','run completion and effort','case isolation','evidence membership','source cutoff','missing telemetry','positive and negative effort pairs','reopened findings','open barriers','open incidents','quality denominator'],'dataset_id':m['dataset_id'],'not_validated':['production IAM','actual agency data','causal inference','statutory compliance','production performance'],'kpi_checks':'kpi_checks.json'}
(root/'validation_report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))

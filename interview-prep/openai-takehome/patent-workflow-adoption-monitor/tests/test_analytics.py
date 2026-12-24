import csv,io,json,unittest,copy,datetime as dt
from pathlib import Path
from analytics import Monitor,DATASET,active,deduplicate,paired_stats,safe_breakdown,ratio,fresh,resolution_episodes,export_csv

class MetricTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m=Monitor();cls.r=cls.m.report();cls.c={c['id']:c for c in cls.r['cards']}
        cls.expected=json.loads(Path('data/kpi_checks.json').read_text()) # Evaluator only: never loaded by app.
    def test_rollout_population_and_pilot_are_distinct(self):
        r=self.r['rollout'];self.assertEqual(r['total_access_target'],15000)
        self.assertEqual(r['employees'],14000);self.assertEqual(r['contractors_in_scope'],1000)
        self.assertEqual(r['contractors_total'],2000);self.assertEqual(r['workflow_pilot_examiners'],300)
        self.assertEqual(sum(g['target'] for g in r['groups']),15000)
        self.assertEqual(len(self.m.workforce),len({r['person_id'] for r in self.m.workforce}))
        self.assertEqual(sum(r['access_role']=='workflow_pilot' for r in self.m.workforce),300)
        self.assertEqual(sum(r['employment_type']=='employee' for r in self.m.workforce),14000)
    def test_technology_center_coverage(self):
        labels=[u['label'] for u in self.r['options']['units']]
        self.assertEqual(len(labels),10)
        for code in ['1600','1700','2100','2400','2600','2800','2900','3600','3700','CRU']:
            self.assertTrue(any(code in label for label in labels))
        self.assertEqual(sum(u['people'] for u in self.r['units']),300)
        self.assertFalse(any('Synthetic' in label for label in labels))
    def test_access_scope_does_not_inflate_workflow_adoption(self):
        filtered=self.m.report({'unit':self.r['options']['units'][0]['id']})
        self.assertEqual(filtered['rollout'],self.r['rollout'])
        self.assertEqual(filtered['scope']['eligible'],30)
        early=self.m.report({'end':'2026-07-20'})
        self.assertEqual(early['rollout']['enabled'],0)
        self.assertEqual(early['rollout']['total_access_target'],15000)
    def test_pilot_roster_seats_match_source_licenses(self):
        for row in self.m.workforce:
            if row['access_role']=='workflow_pilot':
                self.assertEqual(bool(row['enabled_at']),self.m.enabled(row['person_id'],self.r['cutoff']))
    def test_adoption_and_nonadoption_share_denominator(self):
        self.assertAlmostEqual(self.c['repeat_use']['value']+self.c['not_yet_adopted']['value'],100,places=2)
        self.assertGreater(self.c['time_to_use']['value'],0)
        self.assertEqual(self.c['groups_adopted']['value'],sum(u['repeat'] is not None and u['repeat']>=70 for u in self.r['units']))
    def test_journey_coverage_is_case_owner_based(self):
        self.assertEqual([s['key'] for s in self.r['journey']],['intake','claims','search','assess','respond','allow','issue'])
        for stage in self.r['journey']:
            self.assertLessEqual(stage['reviewed_users'],stage['people'])
            self.assertLessEqual(stage['reviewed_applications'],stage['applications'])
            self.assertEqual(stage['coverage'],ratio(stage['reviewed_users'],stage['people']))
        self.assertLess(sum(s['applications'] for s in self.r['journey']),6000)
        r=self.m.report({'unit':self.r['options']['units'][0]['id'],'wave':'1'})
        self.assertEqual(r['journey'],[])
    def test_fixture_parity(self):
        e=self.expected;r=self.r;c=self.c
        self.assertEqual(r['scope']['eligible'],e['examiners']);self.assertEqual(r['scope']['applications'],e['applications'])
        self.assertEqual(r['health']['reviewed_cycles'],e['completed_cycles'])
        self.assertEqual(r['health']['pairs'],e['paired_effort_n']);self.assertEqual(r['health']['negative_pairs'],e['negative_effort_pairs'])
        self.assertEqual(c['paired_effort_difference']['value'],e['median_paired_effort_difference_minutes'])
        self.assertEqual(c['time_recovered']['value'],e['observed_paired_hours_difference'])
        self.assertEqual(r['health']['missed_critical'],e['missed_critical_issues'])
        self.assertIn('4609 / 4770',c['quality']['sample']);self.assertIn('150 / 272',c['repeat_use']['sample'])
    def test_weekly_denominator(self):
        for w in self.r['weekly']:
            self.assertLessEqual(w['users'],w['people']);self.assertEqual(w['rate'],ratio(w['users'],w['people']))
        self.assertIn('101 / 272',self.c['meaningful_weekly_adoption']['sample'])
    def test_window_has_no_future_decisions(self):
        r=self.m.report({'end':'2026-07-20'})
        self.assertEqual(r['incidents'],[]);self.assertEqual(r['gates'],[])
        c={c['id']:c for c in r['cards']};self.assertIsNone(c['repeat_use']['value'])
    def test_case_filters_disable_adoption(self):
        r=self.m.report({'complexity':'high'});c={c['id']:c for c in r['cards']}
        self.assertIsNone(c['repeat_use']['value']);self.assertEqual(r['weekly'],[]);self.assertEqual(r['units'],[])
        self.assertLess(r['scope']['applications'],6000)
    def test_incidents_not_attributed_to_unit(self):
        r=self.m.report({'unit':self.r['options']['units'][0]['id']})
        self.assertEqual(self.r['incidents'],r['incidents']);self.assertTrue(r['safety_pause'])
    def test_suppression_and_exports(self):
        r=self.m.report({'unit':self.r['options']['units'][0]['id'],'wave':'1'})
        self.assertTrue(r['health']['suppressed']);self.assertTrue(all(c['value'] is None for c in r['cards']))
        self.assertEqual(r['units'],[]);self.assertEqual(r['funnel'],[]);self.assertEqual(r['costs'],{})
        exported=list(csv.DictReader(io.StringIO(export_csv(r))))
        self.assertTrue(all(row['value']=='' and row['suppressed']=='True' for row in exported))
    def test_export_consistency(self):
        r=self.m.report({'experience':'experienced'}); rows=list(csv.DictReader(io.StringIO(export_csv(r))))
        for row,c in zip(rows,r['cards']):
            self.assertEqual(json.loads(row['filters']),r['filters']);self.assertEqual(row['definition'],c['definition'])
            self.assertEqual(row['sample'],c['sample']);self.assertEqual(row['value'],'' if c['value'] is None else str(c['value']))
    def test_simulated_supervisor_scope(self):
        r=self.m.report({'role':'supervisor','unit':self.r['options']['units'][4]['id']})
        self.assertEqual(r['filters']['unit'],self.r['options']['units'][0]['id']);self.assertEqual(r['scope']['eligible'],30)
        self.assertNotIn('examiner_id',json.dumps(r));self.assertNotIn('body',r)
    def test_unknown_and_zero_distinct(self):
        self.assertIsNone(self.c['token_and_step_differences']['value']);self.assertIsNone(self.c['operational_transition_time']['value'])
        self.assertEqual(ratio(0,10),0);self.assertIsNone(ratio(0,0))
        p=[({'token_count':0},{'token_count':0}),({'token_count':None},{'token_count':5})]
        self.assertEqual(paired_stats(p,'token_count')['n'],1);self.assertEqual(paired_stats(p,'token_count')['median'],0)
    def test_invalid_filters(self):
        for f in [{'dataset':'other'},{'unit':'no-such-unit'},{'role':'examiner'},{'start':'2026-01-01'},{'end':'2026-99-99'}]:
            with self.assertRaises(ValueError):self.m.report(f)
    def test_condition_only_changes_effort_display(self):
        r=self.m.report({'condition':'baseline'});c={c['id']:c for c in r['cards']}
        self.assertEqual(c['paired_effort_difference']['value'],5.4)
        self.assertNotEqual(c['preparation_and_review_effort']['value'],self.c['preparation_and_review_effort']['value'])
    def test_missing_cost_selection_not_zero(self):
        r=self.m.report({'telemetry':'missing'});c={c['id']:c for c in r['cards']}
        self.assertIsNone(c['cost_per_completed_cycle']['value']);self.assertIsNone(r['costs']['known_usd'])
    def test_no_answer_key_in_runtime(self):
        self.assertNotIn('kpi_checks.json',Path('analytics.py').read_text())
        self.assertNotIn('kpi_checks.json',Path('public/app.js').read_text())

class BoundaryFixtures(unittest.TestCase):
    def event(self,id='e1',at='2026-09-01T12:00:00+00:00',recorded=None,dataset=DATASET,typ='evidence_reviewed',payload=None):
        return {'id':id,'source_system':'test','dataset_id':dataset,'schema_version':1,'occurred_at':at,'recorded_at':recorded or at,'finding_id':'f1','event_type':typ,'payload':payload or {'disposition':'verified','human_confirmed':True}}
    def test_dataset_isolation(self):
        self.assertEqual(len(deduplicate([self.event(),self.event('e2',dataset='OTHER')],DATASET,'2026-09-02T00:00:00+00:00')),1)
    def test_duplicate_delivery(self):
        e=self.event();self.assertEqual(len(deduplicate([e,e.copy()],DATASET,'2026-09-02T00:00:00+00:00')),1)
        bad=e|{'payload':{'changed':True}}
        with self.assertRaises(ValueError):deduplicate([e,bad],DATASET,'2026-09-02T00:00:00+00:00')
    def test_late_event_restatement(self):
        e=self.event(recorded='2026-09-03T00:00:00+00:00')
        self.assertEqual(deduplicate([e],DATASET,'2026-09-02T00:00:00+00:00'),[])
        self.assertEqual(len(deduplicate([e],DATASET,'2026-09-04T00:00:00+00:00')),1)
    def test_reassignment_half_open_boundary(self):
        old={'valid_from':'2026-01-01','valid_to':'2026-09-01'};new={'valid_from':'2026-09-01','valid_to':None}
        self.assertFalse(active(old,'2026-09-01'));self.assertTrue(active(new,'2026-09-01'));self.assertTrue(active(old,'2026-08-31'))
    def test_assignment_and_membership_lookups(self):
        m=Monitor();eid=list(m.people)[0];aid=list(m.apps)[0]
        m.members[eid]=[{'valid_from':'2026-01-01','valid_to':'2026-09-01','unit_id':'old'},{'valid_from':'2026-09-01','valid_to':None,'unit_id':'new'}]
        m.assignments[aid]=[{'examiner_id':eid,'valid_from':'2026-01-01','valid_to':'2026-09-01'}]
        self.assertTrue(m.member(eid,'2026-08-31','old'));self.assertFalse(m.member(eid,'2026-09-01','old'));self.assertTrue(m.member(eid,'2026-09-01','new'))
        self.assertFalse(m.assigned(eid,aid,'2026-09-01'));self.assertFalse(m.assigned('wrong-person',aid,'2026-08-31'))
    def test_revocation(self):
        m=Monitor();eid=list(m.people)[0];m.licenses[eid]=[{'enabled':1,'assigned_at':'2026-08-01','revoked_at':'2026-09-01'}]
        self.assertTrue(m.enabled(eid,'2026-08-31'));self.assertFalse(m.enabled(eid,'2026-09-01'))
    def test_paired_not_difference_of_medians(self):
        p=[({'effort_minutes':1},{'effort_minutes':0}),({'effort_minutes':2},{'effort_minutes':100}),({'effort_minutes':100},{'effort_minutes':99})]
        self.assertEqual(paired_stats(p)['median'],1);self.assertEqual(paired_stats(p)['negative'],1)
    def test_reopened_episode_stays_pending(self):
        es=[self.event(),self.event('e2','2026-09-01T14:00:00+00:00',typ='finding_reported_addressed'),self.event('e3','2026-09-02T14:00:00+00:00',typ='finding_reopened')]
        r=resolution_episodes(es,'2026-09-04T14:00:00+00:00');self.assertEqual(r['closed'][0]['hours'],2);self.assertEqual(r['pending'][0]['age_days'],2);self.assertEqual(r['reopened'],1)
    def test_complementary_suppression(self):
        self.assertEqual(safe_breakdown([{'people':9,'value':5},{'people':100,'value':60}]),[])
        self.assertEqual(len(safe_breakdown([{'people':10},{'people':100}])),2)
    def test_stale_feed(self):
        self.assertEqual(fresh(None,'2026-09-01'),'unknown');self.assertEqual(fresh('2026-08-30','2026-09-01'),'stale');self.assertEqual(fresh('2026-09-01','2026-09-01'),'fresh')

if __name__=='__main__':unittest.main()

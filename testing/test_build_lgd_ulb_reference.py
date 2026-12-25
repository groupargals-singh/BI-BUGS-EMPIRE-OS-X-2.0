"""Unit tests for LGD ULB district crosswalk construction."""
import csv, gzip, json, tempfile, unittest
from pathlib import Path
from scripts.build_lgd_ulb_reference import build, MASTER, COVERAGE, CROSSWALK, AUDIT

class BuildLGDULBReferenceTests(unittest.TestCase):
    def test_build_preserves_unmatched_district_and_coverage_only_ulb(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            master=[{'State Code':'1','State Name':'State A','Local Body Code':'100','Local Body Version':'1',
                     'Local Body Name (In English)':'Town One','Local Body Name (In Local)':'','Localbody Type Code':'5','Census 2011 Code':'1'}]
            coverage=[
                {'State Name (In English)':'State A','Local Body Code':'100','Local Body Name (In English)':'Town One','Census 2011 Code':'1','District Code':'10','District Name (In English)':'District X','Subdistrict Code':'11','Subdistrict Name (In English)':'Sub A','Village Code':'111','Village Name (In English)':'Village 1'},
                {'State Name (In English)':'State A','Local Body Code':'100','Local Body Name (In English)':'Town One','Census 2011 Code':'1','District Code':'10','District Name (In English)':'District X','Subdistrict Code':'11','Subdistrict Name (In English)':'Sub A','Village Code':'112','Village Name (In English)':'Village 2'},
                {'State Name (In English)':'State A','Local Body Code':'200','Local Body Name (In English)':'Town Old','Census 2011 Code':'2','District Code':'99','District Name (In English)':'Old District','Subdistrict Code':'12','Subdistrict Name (In English)':'Sub B','Village Code':'121','Village Name (In English)':'Village 3'},
            ]
            for path,rows in [(root/MASTER.name,master),(root/COVERAGE.name,coverage)]:
                with gzip.open(path,'wt',encoding='utf-8',newline='') as f:
                    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
            (root/'INDIA_LGD_STATES_DISTRICTS.json').write_text(json.dumps({
                'retrieved_utc':'2026-12-25T00:00:00+00:00',
                'state_uts':[{'lgd_state_code':1,'state_name':'State A'}],
                'districts':[{'lgd_district_code':10,'district_name':'District X','lgd_state_code':1,'state_name':'State A'},
                            {'lgd_district_code':20,'district_name':'District No ULB Row','lgd_state_code':1,'state_name':'State A'}]
            }),encoding='utf-8')
            result=build(root); counts=result['counts']
            self.assertEqual(counts['ulb_master_rows'],1)
            self.assertEqual(counts['coverage_rows'],3)
            self.assertEqual(counts['unique_ulb_district_pairs'],2)
            self.assertEqual(counts['coverage_ulbs_without_master'],1)
            self.assertEqual(counts['unmatched_current_official_district_codes'],1)
            with gzip.open(root/CROSSWALK.name,'rt',encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
            matched=next(r for r in rows if r['local_body_code']=='100')
            unmatched=next(r for r in rows if r['local_body_code']=='200')
            self.assertEqual(matched['district_match_status'],'CURRENT_OFFICIAL_LGD_MATCH')
            self.assertEqual(matched['coverage_row_count'],'2')
            self.assertEqual(matched['distinct_village_count'],'2')
            self.assertEqual(unmatched['district_match_status'],'NOT_IN_CURRENT_OFFICIAL_LGD_SNAPSHOT_REVIEW_REQUIRED')
            self.assertEqual(unmatched['master_match_status'],'COVERAGE_ONLY_NO_CURRENT_MASTER_MATCH')
            audit=json.loads((root/AUDIT.name).read_text(encoding='utf-8'))
            self.assertEqual(audit['unmatched_district_codes'][0]['code'],'99')
            self.assertEqual(audit['counts']['current_official_districts_without_coverage'],1)
            self.assertEqual(audit['current_official_districts_without_coverage'][0]['district_code'],'20')

    def test_duplicate_master_codes_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            rows=[{'State Code':'1','State Name':'State A','Local Body Code':'100'}, {'State Code':'1','State Name':'State A','Local Body Code':'100'}]
            for path in (root/MASTER.name,root/COVERAGE.name):
                with gzip.open(path,'wt',encoding='utf-8',newline='') as f:
                    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows if path.name==MASTER.name else [])
            (root/'INDIA_LGD_STATES_DISTRICTS.json').write_text(json.dumps({'state_uts':[],'districts':[]}),encoding='utf-8')
            with self.assertRaisesRegex(ValueError,'duplicate ULB master code'):
                build(root)

if __name__=='__main__': unittest.main()

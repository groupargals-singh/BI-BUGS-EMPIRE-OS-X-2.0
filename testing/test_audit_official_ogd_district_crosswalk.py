import csv
import gzip
import json
import tempfile
import unittest
from pathlib import Path
from scripts.audit_official_ogd_district_crosswalk import audit

class OfficialOgdDistrictAuditTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.data=Path(self.tmp.name)
        lgd={'districts':[{'lgd_district_code':10,'district_name':'Alpha','state_name':'State A'},{'lgd_district_code':11,'district_name':'Beta','state_name':'State A'}]}
        (self.data/'INDIA_LGD_STATES_DISTRICTS.json').write_text(json.dumps(lgd),encoding='utf-8')
        rows=[
          {'entity_type':'District','entity_code':'10','entity_name':'Alpha','state_name_english':'State A'},
          {'entity_type':'District','entity_code':'10','entity_name':'Alpha','state_name_english':'State A'},
          {'entity_type':'District','entity_code':'11','entity_name':'Beta Old Spelling','state_name_english':'State A'},
          {'entity_type':'District','entity_code':'99','entity_name':'Unknown','state_name_english':'State A'},
          {'entity_type':'Village','entity_code':'10','entity_name':'Alpha','state_name_english':'State A'},
        ]
        with gzip.open(self.data/'LGD_OGD_URBAN_LOCAL_BODY_COVERAGE_2026-12-26.csv.gz','wt',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
    def tearDown(self):self.tmp.cleanup()
    def test_matches_codes_and_preserves_variants_and_unknowns(self):
        r=audit(self.data);c=r['counts']
        self.assertEqual(c['district_entity_coverage_rows'],4)
        self.assertEqual(c['unique_nonblank_entity_codes'],3)
        self.assertEqual(c['unique_codes_matched_to_current_lgd'],1)
        self.assertEqual(c['unique_codes_with_same_code_but_name_or_state_variant'],1)
        self.assertEqual(c['unique_codes_absent_from_current_lgd'],1)
        self.assertEqual(r['codes_absent_from_current_lgd'][0]['entity_code'],'99')
        self.assertEqual(r['same_code_name_or_state_variants'][0]['entity_code'],'11')

if __name__=='__main__':unittest.main()

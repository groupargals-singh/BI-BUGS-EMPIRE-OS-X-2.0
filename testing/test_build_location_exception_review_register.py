import csv,json,tempfile,unittest
from pathlib import Path
from scripts.build_location_exception_review_register import build
class LocationExceptionRegisterTests(unittest.TestCase):
 def test_consolidates_sources_without_assignments(self):
  with tempfile.TemporaryDirectory() as td:
   d=Path(td)
   urban={"multi_type_codes":[{"local_body_code":"10","type_variants":["Municipality","Town Panchayat"]}],"multi_name_codes":[{"local_body_code":"11","name_variants":["A","B"]}],"archive_only_codes":["12"],"ogd_only_codes":["13"],"matched_code_name_difference_codes":["14"]}
   district={"codes_absent_from_current_lgd":[{"entity_code":"20","row_count":2,"source_descriptors":[["S","D"]]}],"same_code_name_or_state_variants":[{"entity_code":"21","row_count":1,"source_descriptors":[["S","D2"]],"lgd_state_name":"S"}]}
   (d/"LGD_OGD_URBAN_ULB_RECONCILIATION_2026-12-26.json").write_text(json.dumps(urban));(d/"LGD_OGD_DISTRICT_CROSSWALK_AUDIT_2026-12-26.json").write_text(json.dumps(district))
   (d/"LOCATION_CROSSWALK_FUZZY_REVIEW.csv").write_text("admin1_name,admin2_code,admin2_name,record_count,review_priority\nS,99,Unknown,5,LOW\n")
   result=build(d);self.assertEqual(result["rows"],8);self.assertEqual(result["automatic_assignments"],0)
   with (d/"LGD_GEOLOCATION_EXCEPTION_REVIEW_REGISTER_2026-12-26.csv").open() as f: rows=list(csv.DictReader(f))
   self.assertEqual(len(rows),8);self.assertTrue(all(x["review_status"]=="UNRESOLVED_REVIEW_ONLY" for x in rows));self.assertTrue(all(x["disposition"]=="NO AUTOMATIC CODE OR NAME CHANGE" for x in rows))
if __name__=="__main__": unittest.main()

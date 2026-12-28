import json
import unittest
from pathlib import Path

from scripts.validate_official_ogd_lgd_admin_hierarchy import OUTPUT, audit

ROOT = Path(__file__).resolve().parents[1]


class OfficialOGDLGDAdminHierarchyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_official_snapshot_counts_and_unique_codes(self):
        self.assertEqual(self.result["district_source"]["row_count"], 785)
        self.assertEqual(self.result["district_source"]["unique_state_district_codes"], 785)
        self.assertEqual(self.result["subdistrict_source"]["row_count"], 7151)
        self.assertEqual(self.result["subdistrict_source"]["unique_state_subdistrict_codes"], 7151)

    def test_both_sources_cover_36_states_and_union_territories(self):
        self.assertEqual(self.result["state_coverage"]["district_source_state_count"], 36)
        self.assertEqual(self.result["state_coverage"]["subdistrict_source_state_count"], 36)

    def test_all_subdistrict_parent_codes_resolve_to_same_state_district(self):
        integrity = self.result["parent_integrity"]
        self.assertEqual(integrity["orphan_subdistrict_parent_rows"], 0)
        self.assertEqual(integrity["state_parent_mismatch_rows"], 0)
        self.assertEqual(integrity["duplicate_district_code_keys"], 0)
        self.assertEqual(integrity["duplicate_subdistrict_code_keys"], 0)

    def test_selected_states_have_expected_official_reference_counts(self):
        self.assertEqual(self.result["madhya_pradesh"], {"district_rows": 55, "subdistrict_rows": 435})
        self.assertEqual(self.result["rajasthan"], {"district_rows": 50, "subdistrict_rows": 426})
        self.assertEqual(self.result["uttar_pradesh"], {"district_rows": 75, "subdistrict_rows": 350})

    def test_resource_freshness_is_not_misrepresented_as_row_freshness(self):
        self.assertEqual(self.result["subdistrict_source"]["source_updated_date"], "2026-12-28T03:30:28Z")
        self.assertEqual(self.result["row_level_quality"]["subdistrict_last_updated_value_counts"], {"2024-10-07": 7151})
        self.assertTrue(any("row-level last_updated values are 2024-10-07" in x for x in self.result["findings"]))

    def test_missing_local_language_labels_are_preserved_not_fabricated(self):
        quality = self.result["row_level_quality"]
        self.assertEqual(quality["district_local_name_blank_rows"], 37)
        self.assertEqual(quality["subdistrict_local_name_blank_rows"], 3860)
        self.assertEqual(quality["subdistrict_census2011_code_blank_rows"], 1)

    def test_two_districts_without_subdistrict_rows_are_explicit(self):
        self.assertEqual(len(self.result["parent_integrity"]["districts_without_subdistrict_rows"]), 2)

    def test_ward_remains_outside_these_two_resources(self):
        self.assertTrue(any("do not contain Ward records" in x for x in self.result["findings"]))
        self.assertIn("no public selector", self.result["release_boundary"])

    def test_generated_audit_matches_reproducible_result(self):
        stored = json.loads(OUTPUT.read_text(encoding="utf-8"))
        self.assertEqual(stored, self.result)


if __name__ == "__main__":
    unittest.main()

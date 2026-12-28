import json
import unittest
from pathlib import Path

from scripts.audit_lgd_hierarchy_coverage import (
    DEFAULT_EXCEPTIONS,
    DEFAULT_MANIFEST,
    DEFAULT_SOURCE,
    audit,
)

ROOT = Path(__file__).resolve().parents[1]


class LGDHierarchyCoverageAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit(DEFAULT_SOURCE, DEFAULT_EXCEPTIONS, DEFAULT_MANIFEST)

    def test_source_snapshot_count_and_checksum_are_verified(self):
        source = self.result["source"]
        self.assertEqual(source["observed_rows"], 353197)
        self.assertEqual(source["source_total_records"], 353197)
        self.assertEqual(source["source_sha256"], "154de4394f540b96103cc9a7665f3a89bf59c99b823fefc7abc248e0626cec27")

    def test_subdistrict_source_rows_exist_but_are_not_complete_master(self):
        levels = self.result["hierarchy_levels"]
        self.assertEqual(levels["subdistrict"]["source_entity_type"], "Subistrict")
        self.assertEqual(levels["subdistrict"]["row_count"], 13429)
        self.assertEqual(levels["subdistrict"]["states_with_rows"], 34)

    def test_ward_level_is_absent(self):
        self.assertEqual(self.result["hierarchy_levels"]["ward"]["row_count"], 0)
        self.assertIn("no Ward entityType rows", " ".join(self.result["conclusions"]))

    def test_village_rows_are_not_relabelled_as_wards(self):
        self.assertEqual(self.result["hierarchy_levels"]["village_or_local_body_coverage"]["row_count"], 335900)
        self.assertIn("not Ward records", " ".join(self.result["conclusions"]))

    def test_madhya_pradesh_source_counts_are_explicit(self):
        self.assertEqual(self.result["madhya_pradesh_entity_type_rows"], {
            "District": 384, "Subistrict": 727, "Village": 28920
        })

    def test_partial_and_full_coverage_counts_are_retained(self):
        self.assertEqual(self.result["coverage_type_row_counts"]["Full"], 304348)
        self.assertEqual(self.result["coverage_type_row_counts"]["Partial"], 48849)

    def test_all_exception_rows_remain_unresolved(self):
        exceptions = self.result["exception_register"]
        self.assertEqual(exceptions["total_rows"], 577)
        self.assertEqual(exceptions["review_status_counts"], {"UNRESOLVED_REVIEW_ONLY": 577})

    def test_committed_audit_matches_reproducible_output(self):
        path = ROOT / "docs/MASTER_SPECIFICATION/data/LGD_ADMIN_HIERARCHY_COVERAGE_AUDIT_2026-12-28.json"
        stored = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(stored, self.result)


if __name__ == "__main__":
    unittest.main()

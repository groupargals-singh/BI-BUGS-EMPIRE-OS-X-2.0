"""Tests for the non-authoritative unmatched location crosswalk audit."""
import unittest
from scripts.audit_location_crosswalk_gaps import summarize_unmatched

class LocationCrosswalkGapAuditTests(unittest.TestCase):
    def test_groups_unmatched_records_without_assigning_districts(self):
        rows = [
            {'lgd_district_code': '', 'lgd_state_code': '9', 'admin1_name': 'State A', 'admin2_code': '01', 'admin2_name': 'District X', 'feature_code': 'PPL'},
            {'lgd_district_code': '', 'lgd_state_code': '9', 'admin1_name': 'State A', 'admin2_code': '01', 'admin2_name': 'District X', 'feature_code': 'PPLA'},
            {'lgd_district_code': '100', 'lgd_state_code': '9', 'admin1_name': 'State A', 'admin2_code': '02', 'admin2_name': 'District Y', 'feature_code': 'PPL'},
            {'lgd_district_code': '', 'lgd_state_code': '', 'admin1_name': '', 'admin2_code': '', 'admin2_name': '', 'feature_code': 'PPL'},
        ]
        grouped, metrics = summarize_unmatched(rows)
        self.assertEqual(metrics['unmatched_district_records'], 3)
        self.assertEqual(metrics['unmatched_without_state_crosswalk'], 1)
        self.assertEqual(metrics['unmatched_with_state_only'], 2)
        self.assertEqual(len(grouped), 2)
        self.assertTrue(all(row['crosswalk_status'] == 'UNRESOLVED_REVIEW_REQUIRED' for row in grouped))
        self.assertTrue(all('lgd_district_code' not in row for row in grouped))
        self.assertEqual(grouped[0]['record_count'], 2)

    def test_empty_input_produces_empty_inventory(self):
        grouped, metrics = summarize_unmatched([])
        self.assertEqual(grouped, [])
        self.assertEqual(metrics['unmatched_district_records'], 0)

if __name__ == '__main__':
    unittest.main()

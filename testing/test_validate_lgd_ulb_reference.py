"""Repository integration test for the pinned LGD ULB reference snapshot."""
import unittest
from scripts.validate_lgd_ulb_reference import DATA, validate

class ValidateLGDULBReferenceIntegrationTests(unittest.TestCase):
    def test_repository_ulb_snapshot_passes_strict_integrity_checks(self):
        errors, metrics = validate(DATA)
        self.assertEqual(errors, [])
        self.assertEqual(metrics["ulb_master_rows"], 5050)
        self.assertEqual(metrics["coverage_rows"], 35416)
        self.assertEqual(metrics["ulb_district_pairs"], 5136)
        self.assertEqual(metrics["district_codes_not_in_current_official_lgd"], 12)

if __name__ == "__main__":
    unittest.main()

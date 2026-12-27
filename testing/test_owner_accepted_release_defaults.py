from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
LOG = (ROOT / "docs/DECISIONS/DECISION_LOG.md").read_text(encoding="utf-8")
WORKBOOK = (ROOT / "docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
PACKET = (ROOT / "docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")


class OwnerAcceptedReleaseDefaultsTests(unittest.TestCase):
    def test_canonical_decision_records_owner_acceptance(self):
        self.assertIn("## DEC-BBE-012 — Owner acceptance of conservative Release 1 defaults", LOG)
        self.assertIn("ACCEPTED — OWNER-DIRECTED RELEASE-1 BASELINE", LOG)

    def test_all_eleven_owner_input_groups_have_a_disposition(self):
        self.assertIn("## 21. Owner-accepted Release 1 defaults", WORKBOOK)
        rows = re.findall(r"^\| OI-(\d{2}) \|", WORKBOOK, re.M)
        self.assertEqual(set(rows), {f"{n:02d}" for n in range(1, 12)})

    def test_live_personal_data_processing_remains_blocked(self):
        self.assertIn("do not collect or transmit live customer personal data", LOG)
        self.assertIn("No real customer personal-data collection/transmission", WORKBOOK)

    def test_package_acceptance_and_production_release_are_separate(self):
        self.assertIn("DEC-BBE-013 records the owner's explicit acceptance of the complete Documentation Phase 1 package", PACKET)
        self.assertIn("production release", PACKET.lower())


if __name__ == "__main__":
    unittest.main()

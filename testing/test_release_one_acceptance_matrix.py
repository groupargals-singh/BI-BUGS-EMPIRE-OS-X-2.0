import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKBOOK = (ROOT / "docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
PACKET = (ROOT / "docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")
TEST_SPEC = (ROOT / "docs/MASTER_SPECIFICATION/18_TESTING.md").read_text(encoding="utf-8")


class ReleaseOneAcceptanceMatrixTests(unittest.TestCase):
    def setUp(self):
        self.section = WORKBOOK.split("## 30. Release-1 measurable acceptance checklist", 1)[1]

    def test_only_three_release_one_areas_and_owner_decisions_control(self):
        for value in ("DEC-BBE-011", "DEC-BBE-015", "Contact", "Address", "Previous Work"):
            self.assertIn(value, self.section)

    def test_form_requiredness_is_exact_and_privacy_gated(self):
        for value in ("Name, Mobile number, Pest-control problem", "Email, City/District, Message", "WREQ-DATA-001", "No real customer data"):
            self.assertIn(value, self.section)

    def test_portfolio_and_copy_are_evidence_and_approval_gated(self):
        for value in ("genuine completed-job evidence", "explicit publication permission", "owner-approved language"):
            self.assertIn(value, self.section)

    def test_accessibility_security_and_operations_require_evidence(self):
        for value in ("WCAG 2.2 AA", "synthetic data", "backup/recovery", "rollback"):
            self.assertIn(value, self.section)

    def test_unknown_thresholds_are_not_invented(self):
        for value in ("Do not invent numeric performance budgets", "supported browser versions", "recovery-point/recovery-time targets"):
            self.assertIn(value, self.section)

    def test_owner_packet_records_partial_acceptance_and_remaining_gates(self):
        section = PACKET.split("## 17. Release-1 acceptance checklist", 1)[1]
        self.assertIn("PARTIALLY OWNER-ACCEPTED REQUIREMENT DIRECTION", section)
        self.assertIn("DEC-BBE-017", section)
        self.assertIn("residual technical acceptance thresholds", section)
        self.assertIn("explicit owner authorization", section)

    def test_test_plan_distinguishes_blocked_and_not_applicable(self):
        section = TEST_SPEC.split("## 89.8 Release-1 acceptance", 1)[1]
        self.assertIn("PASS, FAIL, BLOCKED or NOT APPLICABLE", section)
        self.assertIn("synthetic data", section)


if __name__ == "__main__":
    unittest.main()

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKBOOK = (ROOT / "docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
PACKET = (ROOT / "docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")
TEST_SPEC = (ROOT / "docs/MASTER_SPECIFICATION/18_TESTING.md").read_text(encoding="utf-8")
PROGRESS = (ROOT / "docs/MASTER_SPECIFICATION/99_PROJECT_PROGRESS.md").read_text(encoding="utf-8")


class Phase2ExitGateReconciliationTests(unittest.TestCase):
    def setUp(self):
        self.section = WORKBOOK.split("## 32. Phase 2 exit-gate reconciliation", 1)[1]

    def test_all_owner_input_groups_are_mapped(self):
        for group in range(1, 12):
            self.assertIn(f"OI-{group:02d}", self.section)

    def test_phase_two_is_formally_closed_after_owner_acceptance(self):
        self.assertIn("Historical M-117 outcome — superseded by M-130", self.section)
        self.assertIn("PHASE 3 — UI/UX & PRODUCT DESIGN (ACTIVE; PHASE 2 CLOSED AT 100%", PROGRESS)
        self.assertIn("Phase 2 Requirements & Business Discovery 100% (CLOSED)", PROGRESS)

    def test_privacy_and_live_data_gates_remain(self):
        for phrase in ("qualified privacy/legal review", "No live customer data may be collected or transmitted"):
            self.assertIn(phrase, self.section)

    def test_owner_decisions_remain_controlling(self):
        for decision in ("DEC-BBE-009", "DEC-BBE-010", "DEC-BBE-011/-014/-015", "DEC-BBE-012"):
            self.assertIn(decision, self.section)

    def test_portfolio_empty_state_is_allowed(self):
        self.assertIn("empty/withheld state is acceptable", self.section)

    def test_no_unapproved_provider_or_hosting_choice(self):
        for phrase in ("does not choose a provider", "domain control, provider, budget"):
            self.assertIn(phrase, self.section)

    def test_owner_packet_summarizes_actions(self):
        section = PACKET.split("## 19. Phase 2 exit-gate review", 1)[1]
        self.assertIn("READY FOR OWNER ACCEPTANCE", section)
        self.assertIn("privacy purpose/lawful basis", section)

    def test_testing_spec_records_regression_boundary(self):
        section = TEST_SPEC.split("## 89.10 Phase 2 exit-gate reconciliation checks", 1)[1]
        self.assertIn("OI-01–OI-11", section)
        self.assertIn("WREQ-DATA-001 remains proposed", section)


if __name__ == "__main__":
    unittest.main()

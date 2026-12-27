import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DECISIONS = (ROOT / "docs/DECISIONS/DECISION_LOG.md").read_text(encoding="utf-8")
WORKBOOK = (ROOT / "docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
PACKET = (ROOT / "docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")
TESTING = (ROOT / "docs/MASTER_SPECIFICATION/18_TESTING.md").read_text(encoding="utf-8")


class EnquiryWorkflowProposalTests(unittest.TestCase):
    def test_owner_authority_is_derived_from_decision_009(self):
        self.assertIn("DEC-BBE-009", DECISIONS)
        section = DECISIONS.split("## DEC-BBE-009", 1)[1].split("\n## ", 1)[0]
        self.assertIn("sole owner and founder", section)
        self.assertIn("only person authorized to receive, view, and handle", section)

    def test_proposal_preserves_owner_only_and_single_destination(self):
        section = WORKBOOK.split("## 28. Owner-only enquiry handling lifecycle proposal", 1)[1]
        self.assertIn("DEC-BBE-009", section)
        self.assertIn("No implied approval", section)
        self.assertIn("No staff", section)

    def test_no_automated_workflow_or_live_processing_is_authorized(self):
        section = PACKET.split("## 15. Owner-only enquiry handling lifecycle", 1)[1]
        for boundary in ("No additional staff", "No real enquiry data", "not software statuses"):
            self.assertIn(boundary.lower(), section.lower())

    def test_provider_acceptance_is_not_mailbox_receipt(self):
        section = WORKBOOK.split("## 28. Owner-only enquiry handling lifecycle proposal", 1)[1]
        packet_section = PACKET.split("## 15. Owner-only enquiry handling lifecycle", 1)[1]
        self.assertIn("Provider acceptance must not be described as mailbox receipt", packet_section)

    def test_future_tests_are_synthetic_and_conditional(self):
        section = TESTING.split("## 89.6 Owner-only enquiry lifecycle test plan", 1)[1]
        self.assertIn("synthetic data only", section.lower())
        self.assertIn("no live workflow is implemented or authorized", section.lower())


if __name__ == "__main__":
    unittest.main()

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKBOOK = (ROOT / "docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
PACKET = (ROOT / "docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")
TEST_SPEC = (ROOT / "docs/MASTER_SPECIFICATION/18_TESTING.md").read_text(encoding="utf-8")


class ReleaseOneEnquiryValidationProposalTests(unittest.TestCase):
    def setUp(self):
        self.section = WORKBOOK.split("## 31. Enquiry validation", 1)[1]

    def test_six_field_contract_and_decision_015_requiredness_preserved(self):
        for value in ("Name", "Mobile number", "Email", "City/District", "Pest-control problem", "Message", "DEC-BBE-015"):
            self.assertIn(value, self.section)
        self.assertIn("Name | Required", self.section)
        self.assertIn("Mobile number | Required", self.section)
        self.assertIn("Pest-control problem | Required", self.section)
        self.assertIn("Email | Optional", self.section)
        self.assertIn("City / locality | Optional", self.section)
        self.assertIn("Message | Optional", self.section)

    def test_decision_017_supersedes_conflicting_m116_values(self):
        for value in ("2–80 characters", "Indian 10-digit mobile", "maximum 2,000 characters", "superseded by DEC-BBE-017", "Email maximum 254", "remain unapproved proposals"):
            self.assertIn(value, self.section)

    def test_old_name_mobile_and_problem_limits_are_not_current_rules(self):
        self.assertIn("Name 1–100", self.section)
        self.assertIn("Mobile 10–16", self.section)
        self.assertIn("problem free text 3–500", self.section)
        self.assertIn("must not be used as current rules", self.section)

    def test_no_new_fields_or_unapproved_integrations(self):
        for value in ("No attachments", "Do not add external CAPTCHA", "no OTP", "SMS", "WhatsApp"):
            self.assertIn(value, self.section)

    def test_privacy_purpose_is_not_a_legal_basis(self):
        for value in ("candidate purpose statement", "not an adopted lawful basis", "qualified reviewer"):
            self.assertIn(value, self.section)

    def test_owner_only_and_provider_gates_remain(self):
        for value in ("DEC-BBE-009", "provider/processor", "mailbox", "No real-data endpoint"):
            self.assertIn(value, self.section)

    def test_delivery_semantics_do_not_claim_mailbox_receipt(self):
        self.assertIn("Provider acceptance is not proof of mailbox receipt", self.section)

    def test_owner_packet_keeps_proposal_unapproved(self):
        section = PACKET.split("## 18. Detailed enquiry validation", 1)[1]
        self.assertIn("DEC-BBE-017", section)
        self.assertIn("No live customer-data processing is authorized", section)
        self.assertIn("No live customer-data processing is authorized", section)

    def test_future_tests_are_synthetic_only(self):
        section = TEST_SPEC.split("## 89.9 Enquiry validation", 1)[1]
        self.assertIn("synthetic fixtures", section)
        self.assertIn("No live form processing is approved", section)


if __name__ == "__main__":
    unittest.main()

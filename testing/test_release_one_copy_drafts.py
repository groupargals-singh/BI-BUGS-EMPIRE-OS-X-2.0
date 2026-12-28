import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKBOOK = (ROOT / "docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
PACKET = (ROOT / "docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")


class ReleaseOneCopyDraftTests(unittest.TestCase):
    def setUp(self):
        self.section = WORKBOOK.split("## 29. Release-1 public copy drafts", 1)[1]

    def test_exact_owner_supplied_contact_facts_are_preserved(self):
        for value in (
            "BI-BUGS Pest Control Services Pvt Ltd",
            "7049967806",
            "7869120139",
            "bibugspest24@gmail.com",
            "Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001",
        ):
            self.assertIn(value, self.section)

    def test_english_and_hindi_drafts_precede_later_bilingual_decision(self):
        self.assertIn("English public-copy option", self.section)
        self.assertIn("Hindi public-copy option", self.section)
        self.assertIn("bilingual language scope was later approved", self.section)
        decision = (ROOT / "docs/DECISIONS/DECISION_LOG.md").read_text(encoding="utf-8")
        self.assertIn("DEC-BBE-016", decision)
        self.assertIn("Hindi and English", decision)

    def test_no_unverified_claims_or_live_form_promise(self):
        for boundary in (
            "Do not add claims",
            "Do not imply the enquiry form is live",
            "Do not create sample portfolio entries",
            "historical draft options",
            "not published",
        ):
            self.assertIn(boundary.lower(), self.section.lower())

    def test_previous_work_remains_evidence_gated(self):
        self.assertIn("Verified work records will be shown here only", self.section)
        self.assertIn("सत्यापित कार्य रिकॉर्ड", self.section)

    def test_owner_packet_keeps_publication_gate(self):
        section = PACKET.split("## 16. Release-1 public copy options", 1)[1]
        self.assertIn("HISTORICAL DRAFT", section)
        self.assertIn("DEC-BBE-016 later approved both Hindi and English", section)


if __name__ == "__main__":
    unittest.main()

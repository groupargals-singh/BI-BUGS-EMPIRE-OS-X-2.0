import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WB = (ROOT / "docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
PACKET = (ROOT / "docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")
TESTS = (ROOT / "docs/MASTER_SPECIFICATION/18_TESTING.md").read_text(encoding="utf-8")


class M126BilingualCopyIATests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.section = WB.split("## 39. M-126", 1)[1]

    def test_exact_three_approved_public_areas(self):
        for value in ("Contact", "Address", "Previous Work"):
            self.assertIn(value, self.section)
        self.assertIn("exactly the three owner-approved public areas", self.section)

    def test_bilingual_copy_is_present(self):
        for value in ("Recommended English copy", "Recommended Hindi copy", "पूछताछ के लिए नीचे दिए गए फोन नंबर"):
            self.assertIn(value, self.section)

    def test_owner_supplied_contact_and_address_are_exact(self):
        for value in ("7049967806", "7869120139", "bibugspest24@gmail.com",
                      "Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001"):
            self.assertIn(value, self.section)

    def test_previous_work_remains_evidence_gated(self):
        self.assertIn("verified and approved for publication", self.section)
        self.assertIn("empty/withheld", self.section)

    def test_layout_and_language_control_are_proposals(self):
        self.assertIn("proposal, not an owner decision", self.section)
        self.assertIn("default/switcher persistence", self.section)
        self.assertIn("remain open", self.section)

    def test_no_live_form_success_or_incomplete_ward_claim(self):
        self.assertIn("must remain non-operational", self.section)
        self.assertIn("Do not show a fake success message", self.section)
        self.assertIn("Ward data is not yet acquired", self.section)

    def test_owner_packet_does_not_reopen_language_selection(self):
        self.assertIn("Do not ask the owner to re-select Hindi/English", PACKET)
        self.assertIn("M-126 Section 39", PACKET)

    def test_dec016_language_scope_is_not_reopened(self):
        self.assertIn("Hindi/English language scope is approved under DEC-BBE-016", WB)
        self.assertIn("Hindi/English scope is already approved under DEC-BBE-016", WB)

    def test_m117_exit_gate_no_longer_asks_to_choose_language(self):
        block = WB.split("## 32. Phase 2 exit-gate", 1)[1].split("## 33.", 1)[0]
        self.assertIn("owner review of final bilingual copy/layout/navigation", block)
        self.assertNotIn("choose launch language", block)

    def test_wreq_ux002_no_longer_treats_language_scope_as_unresolved(self):
        requirements = (ROOT / "docs/MASTER_SPECIFICATION/31_WEBSITE_REQUIREMENTS.md").read_text(encoding="utf-8")
        block = requirements.split("## 37. WREQ-UX-002", 1)[1].split("## 38.", 1)[0]
        self.assertIn("Hindi and English scope is owner-approved", block)
        self.assertIn("default language", block)
        self.assertIn("WREQ-UX-003", block)

    def test_future_testing_plan_exists(self):
        self.assertIn("89.19 M-126", TESTS)


if __name__ == "__main__":
    unittest.main()

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "docs" / "MASTER_SPECIFICATION"


class Release1UiUxBlueprintTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.blueprint = (SPEC / "38_RELEASE1_UI_UX_BLUEPRINT.md").read_text(encoding="utf-8")
        cls.requirements = (SPEC / "31_WEBSITE_REQUIREMENTS.md").read_text(encoding="utf-8")
        cls.decisions = (SPEC / "25_DECISION_REGISTRY.md").read_text(encoding="utf-8")

    def test_public_scope_includes_services_and_three_existing_areas(self):
        for phrase in ("Contact", "Business Address", "Previous Work"):
            self.assertIn(phrase, self.blueprint)
        self.assertIn("Services", self.blueprint)
        self.assertIn("four primary experiences", self.blueprint)
        self.assertIn("not a public website section", self.blueprint)

    def test_bilingual_scope_and_owner_choices_are_not_silently_assumed(self):
        self.assertIn("Hindi and English are both required", self.blueprint)
        self.assertIn("Still requires owner choice", self.blueprint)
        self.assertIn("initial/default language", self.blueprint)
        self.assertIn("persistence", self.blueprint)

    def test_form_contract_preserves_owner_decisions(self):
        for phrase in ("Name", "Mobile number", "Email", "State", "District",
                       "Tehsil", "Ward", "Pest-control problem", "Message",
                       "2–80 characters", "10-digit mobile", "2,000 characters"):
            self.assertIn(phrase, self.blueprint)
        self.assertIn("DEC-BBE-017", self.blueprint)
        self.assertIn("selectable", self.requirements.lower())

    def test_location_and_problem_catalogue_are_not_misrepresented(self):
        self.assertIn("no Ward rows", self.blueprint)
        self.assertIn("manual fallback", self.blueprint)
        self.assertIn("not a claim that every listed service is available", self.blueprint)
        self.assertIn("conditional free-text field", self.blueprint)

    def test_previous_work_and_admin_security_boundaries(self):
        self.assertIn("genuine owner-supplied evidence", self.blueprint)
        self.assertIn("not linked from public navigation", self.blueprint)
        self.assertIn("No staff accounts", self.blueprint)
        self.assertIn("server-side authorization", self.blueprint)

    def test_no_live_processing_or_release_authority(self):
        for phrase in ("must not accept, store, transmit or email real visitor data",
                       "not permission to implement live data processing",
                       "separate owner release authorization"):
            self.assertIn(phrase, self.blueprint)

    def test_design_proposal_and_accessibility_claim_boundaries(self):
        self.assertIn("exact brand tokens remain under review", self.blueprint.lower())
        self.assertIn("WCAG 2.2 AA remains a proposed target", self.blueprint)
        self.assertIn("No specific colour palette, logo", self.blueprint)
        self.assertIn("4D/5D", self.blueprint)
        self.assertIn("premium, modern, colourful", self.blueprint)


if __name__ == "__main__":
    unittest.main()

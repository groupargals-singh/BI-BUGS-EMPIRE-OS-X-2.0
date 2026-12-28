from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "docs/MASTER_SPECIFICATION"


class Phase2CompletionBaselineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.req = (SPEC / "31_WEBSITE_REQUIREMENTS.md").read_text(encoding="utf-8")
        cls.wb = (SPEC / "32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
        cls.gates = (SPEC / "37_PHASE2_GATE_REGISTER.md").read_text(encoding="utf-8")

    def test_validation_contract_covers_twenty_boundary_cases(self):
        section = self.req.split("## 43. M-130", 1)[1].split("## 44.", 1)[0]
        for n in range(1, 21):
            self.assertIn(f"N-{n:02d}", section)

    def test_owner_approved_field_rules_are_preserved(self):
        for rule in ("2–80", "Indian mobile only", "no OTP", "max 2,000 characters", "Pest problem"):
            self.assertIn(rule, self.req)
        self.assertIn("Other detail” field remains disabled", self.req)

    def test_downstream_gates_do_not_block_discovery_closure(self):
        self.assertIn("Not Phase 2 completion conditions", self.req)
        self.assertIn("provider already be purchased", self.req)
        self.assertIn("privacy/legal review", self.req)

    def test_gate_register_has_corrected_phase_boundary(self):
        self.assertIn("Corrected distinction: Phase 2 exit vs downstream release gates", self.gates)
        self.assertIn("READY FOR PHASE 3 REVIEW", self.gates)
        self.assertIn("REQUIREMENTS SPECIFIED; PROVIDER UNSELECTED", self.gates)
        self.assertIn("CLOSED at 100%", self.gates)

    def test_workbook_maps_later_phase_dependencies(self):
        self.assertIn("M-130 — Phase 2 exit boundary and later-phase dependency map", self.wb)
        self.assertIn("production provider already be purchased", self.req)


if __name__ == "__main__":
    unittest.main()

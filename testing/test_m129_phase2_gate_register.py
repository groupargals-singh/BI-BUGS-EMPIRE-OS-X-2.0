from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "docs/MASTER_SPECIFICATION"
REGISTER = SPEC / "37_PHASE2_GATE_REGISTER.md"


class Phase2GateRegisterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = REGISTER.read_text(encoding="utf-8")

    def test_all_fifteen_gates_are_present(self):
        for gate in range(1, 16):
            self.assertIn(f"G-{gate:02d}", self.text)

    def test_owner_decisions_are_not_reopened(self):
        for decision in ("DEC-BBE-009", "DEC-BBE-010", "DEC-BBE-011",
                         "DEC-BBE-012", "DEC-BBE-013", "DEC-BBE-014",
                         "DEC-BBE-015", "DEC-BBE-016", "DEC-BBE-017"):
            self.assertIn(decision, self.text)

    def test_hard_privacy_and_provider_gates_fail_closed(self):
        self.assertIn("No live collection, storage or transmission", self.text)
        self.assertIn("No provider selected", self.text)
        self.assertIn("Absolute hard block", self.text)

    def test_deferrable_features_have_safe_fallbacks(self):
        self.assertIn("Manual locality/address entry", self.text)
        self.assertIn("Empty/withheld state", self.text)
        self.assertIn("Manual entry only; permission not requested", self.text)

    def test_phase_two_is_ready_but_not_closed_without_owner_acceptance(self):
        self.assertIn("READY FOR OWNER ACCEPTANCE", self.text)
        self.assertIn("CLOSED at 100%", self.text)
        self.assertIn("owner explicitly accepts", self.text)


if __name__ == "__main__":
    unittest.main()

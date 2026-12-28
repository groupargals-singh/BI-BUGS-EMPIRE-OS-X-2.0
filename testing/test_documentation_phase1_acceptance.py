from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
LOG = (ROOT / "docs/DECISIONS/DECISION_LOG.md").read_text(encoding="utf-8")
REGISTRY = (ROOT / "docs/MASTER_SPECIFICATION/25_DECISION_REGISTRY.md").read_text(encoding="utf-8")
MATRIX = (ROOT / "docs/MASTER_SPECIFICATION/DOCUMENTATION_COMPLETION_MATRIX.md").read_text(encoding="utf-8")
PACKET = (ROOT / "docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")
PROGRESS = (ROOT / "docs/MASTER_SPECIFICATION/99_PROJECT_PROGRESS.md").read_text(encoding="utf-8")

class DocumentationPhase1AcceptanceTests(unittest.TestCase):
    def test_owner_acceptance_is_canonical(self):
        self.assertIn("## DEC-BBE-013 — Formal acceptance of BI-BUGS Documentation Phase 1 package", LOG)
        self.assertIn("ACCEPTED — DOCUMENTATION PHASE 1 PACKAGE", LOG)

    def test_registry_includes_acceptance(self):
        self.assertIn("| DEC-BBE-013 |", REGISTRY)
        self.assertIn("Seventeen owner decisions are recorded", REGISTRY)
        self.assertIn("| DEC-BBE-014 |", REGISTRY)

    def test_matrix_is_exactly_100_percent_and_closed(self):
        self.assertIn("| **Total** | **100%** |  | **100.00%** |", MATRIX)
        self.assertIn("Phase 1 is CLOSED", MATRIX)

    def test_acceptance_does_not_authorize_production_release(self):
        self.assertIn("does not mean the website or any product feature is implemented", LOG)
        self.assertIn("production deployment", LOG.lower())
        self.assertIn("Phase 1 is CLOSED at 100%", PACKET)

    def test_progress_records_m105(self):
        self.assertIn("## M-105 — Documentation Phase 1 owner acceptance and closure", PROGRESS)
        self.assertIn("## M-106 — Phase 2 owner-approved enquiry schema", PROGRESS)

if __name__ == "__main__":
    unittest.main()

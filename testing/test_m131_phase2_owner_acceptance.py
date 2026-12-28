from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SPEC = DOCS / "MASTER_SPECIFICATION"

class Phase2OwnerAcceptanceTests(unittest.TestCase):
    def test_decision_018_is_canonical_and_complete(self):
        log = (DOCS / "DECISIONS/DECISION_LOG.md").read_text(encoding="utf-8")
        registry = (SPEC / "25_DECISION_REGISTRY.md").read_text(encoding="utf-8")
        block = log.split("## DEC-BBE-018", 1)[1]
        for field in ("Status:", "Date:", "Owner / approver:", "Context and constraints:",
                      "Options considered:", "Evidence, assumptions, and uncertainty:",
                      "Decision and rationale:", "Consequences, risks, and alternatives rejected:",
                      "Related requirements, features, modules, commits, and tests:",
                      "Reversal conditions / review date:"):
            self.assertIn(field, block)
        self.assertIn("DEC-BBE-018", registry)
        self.assertIn("eighteen canonical decision-log entries", registry)

    def test_phase_two_closed_and_phase_three_active(self):
        progress = (SPEC / "99_PROJECT_PROGRESS.md").read_text(encoding="utf-8")
        self.assertIn("PHASE 3 — UI/UX & PRODUCT DESIGN (ACTIVE; PHASE 2 CLOSED AT 100%", progress)
        self.assertIn("Phase 2 Requirements & Business Discovery 100% (CLOSED)", progress)
        self.assertIn("Phase 3 UI/UX & Product Design is now active", progress)

    def test_acceptance_boundary_preserves_downstream_gates(self):
        packet = (SPEC / "36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")
        decision = (DOCS / "DECISIONS/DECISION_LOG.md").read_text(encoding="utf-8")
        for phrase in ("No live personal-data collection", "purchases", "production deployment"):
            self.assertIn(phrase, packet)
            self.assertIn(phrase, decision)

    def test_traceability_and_roadmaps_record_transition(self):
        audit = (SPEC / "34_CROSS_DOCUMENT_TRACEABILITY_AUDIT.md").read_text(encoding="utf-8")
        roadmap = (DOCS / "ROADMAP/PHASES.md").read_text(encoding="utf-8")
        index = (SPEC / "00_MASTER_INDEX.md").read_text(encoding="utf-8")
        for content in (audit, roadmap, index):
            self.assertIn("DEC-BBE-018", content)
            self.assertIn("Phase 2", content)
            self.assertIn("Phase 3", content)

if __name__ == "__main__":
    unittest.main()

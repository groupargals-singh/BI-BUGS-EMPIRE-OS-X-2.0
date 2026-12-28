import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WB = (ROOT / "docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
PACKET = (ROOT / "docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")
TESTS = (ROOT / "docs/MASTER_SPECIFICATION/18_TESTING.md").read_text(encoding="utf-8")
TRACE = (ROOT / "docs/MASTER_SPECIFICATION/34_CROSS_DOCUMENT_TRACEABILITY_AUDIT.md").read_text(encoding="utf-8")

class M124AcceptanceMatrixTests(unittest.TestCase):
    def test_criterion_disposition_table_covers_release_one_matrix(self):
        block = WB.split("### 30.1A M-124", 1)[1].split("### 30.2", 1)[0]
        for criterion in ("ACC-CNT-01", "ACC-FRM-01", "ACC-FRM-02", "ACC-FRM-03", "ACC-ADDR-01", "ACC-WORK-01", "ACC-COPY-01", "ACC-SCOPE-01", "ACC-MOB-01", "ACC-A11Y-01", "ACC-SEC-01", "ACC-COMP-01", "ACC-OPS-01"):
            self.assertIn(criterion, block)

    def test_dec017_is_limited_to_explicit_accepted_direction(self):
        block = WB.split("### 30.1A M-124", 1)[1].split("### 30.2", 1)[0]
        self.assertIn("DEC-BBE-017", block)
        self.assertIn("does not make every proposed threshold", block)
        self.assertIn("is claimed implemented", block)

    def test_owner_packet_no_longer_requests_reapproval_of_accepted_rules(self):
        block = PACKET.split("## 17. Release-1 acceptance", 1)[1].split("## 18.", 1)[0]
        self.assertIn("DEC-BBE-017", block)
        self.assertIn("Do not ask the owner to re-approve", block)

    def test_testing_plan_uses_approved_rules_and_preserves_gates(self):
        block = TESTS.split("## 89.8 Release-1 acceptance", 1)[1].split("## 89.9", 1)[0]
        self.assertIn("owner-approved Name/mobile/Email/Message/problem-choice rules", block)
        self.assertIn("Residual technical thresholds still need approval", block)
        self.assertIn("Use synthetic data only", block)

    def test_traceability_records_partial_oi11_resolution(self):
        self.assertIn("## 47. M-124", TRACE)
        self.assertIn("OI-11 is partially resolved", TRACE)

if __name__ == "__main__":
    unittest.main()

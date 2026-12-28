import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOG = (ROOT / "docs/DECISIONS/DECISION_LOG.md").read_text(encoding="utf-8")
REG = (ROOT / "docs/MASTER_SPECIFICATION/25_DECISION_REGISTRY.md").read_text(encoding="utf-8")
REQ = (ROOT / "docs/MASTER_SPECIFICATION/31_WEBSITE_REQUIREMENTS.md").read_text(encoding="utf-8")
WB = (ROOT / "docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
PACKET = (ROOT / "docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")
TESTS = (ROOT / "docs/MASTER_SPECIFICATION/18_TESTING.md").read_text(encoding="utf-8")

class OwnerAmendedReleaseOneDecisionTests(unittest.TestCase):
    def test_decision_is_canonical_and_registered(self):
        self.assertIn("## DEC-BBE-017", LOG)
        self.assertIn("ACCEPTED — OWNER-DIRECTED REQUIREMENTS WITH IMPLEMENTATION AND PRIVACY GATES", LOG)
        self.assertIn("| DEC-BBE-017 |", REG)
        self.assertIn("Seventeen owner decisions are recorded", REG)

    def test_location_hierarchy_and_permission_based_fallback(self):
        block = REQ.split("## 40. WREQ-GEO-002", 1)[1]
        for value in ("State → District → Tehsil → Ward", "only after a clear user action", "manual correction", "postal PIN", "not implemented"):
            self.assertIn(value, block)

    def test_admin_and_customer_history_are_owner_only(self):
        block = REQ.split("## 41. WREQ-ADM-001", 1)[1]
        for value in ("sole administrator", "User ID and password", "name, mobile number or address", "No staff accounts", "not tested or released"):
            self.assertIn(value, block)

    def test_problem_choices_and_validation_rules_are_recorded(self):
        block = REQ.split("## 39. WREQ-CJ-006", 1)[1]
        for value in ("2–80", "10 digits", "+91", "2,000", "select", "Other / अन्य"):
            self.assertIn(value, block)

    def test_security_is_a_requirement_not_a_claim(self):
        block = REQ.split("## 42. WREQ-SEC-001", 1)[1]
        for value in ("password hashing", "least-privilege", "not implemented", "not tested"):
            self.assertIn(value, block)

    def test_privacy_and_live_processing_remain_blocked(self):
        self.assertIn("No live personal-data collection", LOG.split("## DEC-BBE-017", 1)[1])
        self.assertIn("no live geolocation", REQ.lower())

    def test_cross_document_traceability_and_test_plan_exist(self):
        self.assertIn("DEC-BBE-017", PACKET)
        self.assertIn("89.12 DEC-BBE-017", TESTS)

if __name__ == "__main__":
    unittest.main()

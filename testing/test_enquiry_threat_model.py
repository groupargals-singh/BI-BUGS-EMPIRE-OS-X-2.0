import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SECURITY = (ROOT / "docs/MASTER_SPECIFICATION/15_SECURITY.md").read_text(encoding="utf-8")
TESTING = (ROOT / "docs/MASTER_SPECIFICATION/18_TESTING.md").read_text(encoding="utf-8")
WORKBOOK = (ROOT / "docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
PACKET = (ROOT / "docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")


class EnquiryThreatModelTests(unittest.TestCase):
    def test_stride_threat_classes_are_all_covered(self):
        section = SECURITY.split("## 90.2 Enquiry threat model", 1)[1]
        for threat in (
            "Spoofing", "Tampering", "Repudiation",
            "Information disclosure", "Denial of service",
            "Elevation of privilege",
        ):
            self.assertIn(threat, section)

    def test_owner_approved_requiredness_is_referenced(self):
        section = SECURITY.split("## 90.2 Enquiry threat model", 1)[1]
        self.assertIn("DEC-BBE-015", section)
        self.assertIn("Name, Mobile number and Pest-control problem required", section)
        self.assertIn("Email, City/District and Message optional", section)

    def test_threat_model_does_not_authorize_live_processing(self):
        section = SECURITY.split("## 90.2 Enquiry threat model", 1)[1]
        for boundary in (
            "NOT AN IMPLEMENTATION",
            "not authorized to collect or transmit real data",
            "No provider",
            "No production customer data",
            "NOT APPROVED FOR PRODUCTION",
        ):
            self.assertIn(boundary.lower(), section.lower())

    def test_security_test_plan_requires_synthetic_data(self):
        section = TESTING.split("## 89.5 Enquiry threat-model test plan", 1)[1]
        self.assertIn("synthetic data exclusively", section.lower())
        for test_area in ("Schema and tampering", "Injection and output safety",
                          "Request integrity", "Abuse and availability",
                          "Authorization and secrets", "Privacy leakage",
                          "Delivery correctness", "Accessibility and UX"):
            self.assertIn(test_area, section)

    def test_cross_document_links_are_present(self):
        self.assertIn("Specification 15 Section 90.2", WORKBOOK)
        self.assertIn("Testing Specification 18 Section 89.5", WORKBOOK)
        self.assertIn("Specification 15 Section 90.2", PACKET)
        self.assertIn("Testing Specification 18 Section 89.5", PACKET)


if __name__ == "__main__":
    unittest.main()

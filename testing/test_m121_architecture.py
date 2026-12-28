import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEC = (ROOT / "docs/MASTER_SPECIFICATION/15_SECURITY.md").read_text(encoding="utf-8")
WB = (ROOT / "docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
TESTS = (ROOT / "docs/MASTER_SPECIFICATION/18_TESTING.md").read_text(encoding="utf-8")
PACKET = (ROOT / "docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")
TRACE = (ROOT / "docs/MASTER_SPECIFICATION/34_CROSS_DOCUMENT_TRACEABILITY_AUDIT.md").read_text(encoding="utf-8")
PROGRESS = (ROOT / "docs/MASTER_SPECIFICATION/99_PROJECT_PROGRESS.md").read_text(encoding="utf-8")

class M121ArchitectureTests(unittest.TestCase):
    def test_location_hierarchy_governance_and_fallback(self):
        for value in ("State → District → Tehsil → Ward", "source identifier", "licensing/redistribution",
                      "publish that version atomically", "manual text entry", "stored by default"):
            self.assertIn(value, SEC)

    def test_customer_domains_and_lookup_safeguards(self):
        for value in ("Enquiry:", "Customer record:", "Interaction/history item:", "Do not automatically promote",
                      "bounded, paginated", "never auto-merged", "correction, export, restriction and deletion"):
            self.assertIn(value, SEC)

    def test_owner_only_admin_security(self):
        for value in ("exactly one owner account", "Argon2id", "scrypt", "server-side authorization",
                      "HttpOnly, SameSite", "CSRF protection", "Never store session tokens in localStorage"):
            self.assertIn(value, SEC)

    def test_stride_and_no_live_approval(self):
        for value in ("Spoofing:", "Tampering:", "Repudiation:", "Information disclosure:",
                      "Denial of service:", "Elevation of privilege:", "No live location request"):
            self.assertIn(value, SEC)

    def test_cross_document_traceability_and_progress(self):
        self.assertIn("## 36. M-121", WB)
        self.assertIn("89.14 M-121", TESTS)
        self.assertIn("## 23. M-121", PACKET)
        self.assertIn("## 44. M-121", TRACE)
        self.assertIn("## M-121", PROGRESS)

if __name__ == "__main__":
    unittest.main()

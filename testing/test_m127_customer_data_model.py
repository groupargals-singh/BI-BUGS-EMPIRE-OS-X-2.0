import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = (ROOT / "docs/MASTER_SPECIFICATION/09_DATABASE_ARCHITECTURE.md").read_text(encoding="utf-8")
REG = (ROOT / "docs/MASTER_SPECIFICATION/23_DATABASE_REGISTRY.md").read_text(encoding="utf-8")
WB = (ROOT / "docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
PACKET = (ROOT / "docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")
TESTS = (ROOT / "docs/MASTER_SPECIFICATION/18_TESTING.md").read_text(encoding="utf-8")


class M127CustomerDataModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.section = DB.split("## 89. M-127", 1)[1]

    def test_enquiry_and_customer_are_separate_domains(self):
        self.assertIn("Enquiry:", self.section)
        self.assertIn("Customer:", self.section)
        self.assertIn("does not automatically become a Customer", self.section)

    def test_only_proposed_registry_ids_are_reserved(self):
        block = REG.split("## 20. BI-BUGS proposed logical data entities", 1)[1]
        for number in range(1, 13):
            self.assertIn(f"DATA-{number:04d}", block)
        self.assertIn("PROPOSED only", block)
        self.assertIn("verified application database inventory remains empty", block.lower())

    def test_owner_only_account_and_session_boundary(self):
        self.assertIn("Exactly one owner account", self.section)
        self.assertIn("no public registration, staff account", self.section)
        self.assertIn("hashed token", self.section)

    def test_no_automatic_promotion_or_fuzzy_merge(self):
        self.assertIn("never automatic", self.section)
        self.assertIn("no automatic merge", self.section)
        self.assertIn("does not automatically become a customer", self.section.lower())

    def test_search_index_leakage_is_explicit(self):
        self.assertIn("keyed HMAC blind index", self.section)
        self.assertIn("equality leakage", self.section)
        self.assertIn("Partial name/address token indexes are not selected", self.section)

    def test_pii_encryption_and_audit_redaction(self):
        self.assertIn("authenticated encryption", self.section)
        self.assertIn("No password, session token, enquiry body", self.section)
        self.assertIn("keys must be stored outside the database", self.section)

    def test_customer_source_privacy_and_lifecycle_gates_remain(self):
        self.assertIn("No existing customer list", self.section)
        self.assertIn("lawful basis", self.section)
        self.assertIn("DEC-BBE-010", self.section)
        self.assertIn("WREQ-DATA-001", self.section)

    def test_cross_document_traceability_and_no_implementation_claim(self):
        self.assertIn("## 40. M-127", WB)
        self.assertIn("## 28. M-127", PACKET)
        self.assertIn("89.20 M-127", TESTS)
        self.assertIn("No application database", self.section)


if __name__ == "__main__":
    unittest.main()

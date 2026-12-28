import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEC = (ROOT / "docs/MASTER_SPECIFICATION/15_SECURITY.md").read_text(encoding="utf-8")
REQ = (ROOT / "docs/MASTER_SPECIFICATION/31_WEBSITE_REQUIREMENTS.md").read_text(encoding="utf-8")
TESTS = (ROOT / "docs/MASTER_SPECIFICATION/18_TESTING.md").read_text(encoding="utf-8")
WORKBOOK = (ROOT / "docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
PACKET = (ROOT / "docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")


class M128EnquiryDeliveryRecoveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.section = SEC.split("## 92. M-128", 1)[1]

    def test_delivery_states_are_distinct(self):
        for state in ("VALIDATION_REJECTED", "NOT_SENT", "PROVIDER_ACCEPTED",
                      "PROVIDER_REJECTED", "DELIVERY_UNKNOWN",
                      "PROVIDER_DELIVERED", "BOUNCED_OR_FAILED"):
            self.assertIn(state, self.section)

    def test_provider_acceptance_is_not_owner_receipt(self):
        self.assertIn("not proof of inbox receipt", self.section)
        self.assertIn("never claim owner has read it", self.section)

    def test_ambiguous_timeout_has_no_blind_retry(self):
        self.assertIn("do not automatically retry unless provider idempotency", self.section)
        self.assertIn("stop automatic retry", self.section)

    def test_idempotency_is_per_logical_submission(self):
        self.assertIn("same key only when retrying the same logical submission", self.section)
        self.assertIn("new user submission gets a new key", self.section)

    def test_no_pii_dedup_or_silent_drop(self):
        self.assertIn("Never deduplicate different submissions by matching name", self.section)
        self.assertIn("Do not silently discard an enquiry", self.section)

    def test_no_unapproved_queue_or_browser_persistence(self):
        self.assertIn("No durable application queue", self.section)
        self.assertIn("browser storage", self.section)
        self.assertIn("separately approved database-backed design", self.section)

    def test_only_owner_recipient_and_phone_fallbacks(self):
        self.assertIn("bibugspest24@gmail.com", self.section)
        self.assertIn("7049967806 and 7869120139", self.section)
        self.assertIn("does not authorize a new recipient", self.section)

    def test_provider_and_dns_evidence_are_not_assumed(self):
        self.assertIn("SPF, DKIM, DMARC", self.section)
        self.assertIn("do not claim these records exist", self.section)
        self.assertIn("No provider", self.section)

    def test_traceability_and_test_plan_exist(self):
        self.assertIn("M-128 delivery semantics addendum", REQ)
        self.assertIn("89.21 M-128", TESTS)
        self.assertIn("## 41. M-128", WORKBOOK)
        self.assertIn("## 29. M-128", PACKET)

    def test_live_processing_remains_blocked(self):
        self.assertIn("no personal data may be collected or transmitted", self.section)
        self.assertIn("live form activation", self.section)


if __name__ == "__main__":
    unittest.main()

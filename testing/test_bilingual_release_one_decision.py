import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOG = (ROOT / 'docs/DECISIONS/DECISION_LOG.md').read_text(encoding='utf-8')
REG = (ROOT / 'docs/MASTER_SPECIFICATION/25_DECISION_REGISTRY.md').read_text(encoding='utf-8')
REQ = (ROOT / 'docs/MASTER_SPECIFICATION/31_WEBSITE_REQUIREMENTS.md').read_text(encoding='utf-8')
WB = (ROOT / 'docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md').read_text(encoding='utf-8')
PACKET = (ROOT / 'docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md').read_text(encoding='utf-8')

class BilingualReleaseOneDecisionTests(unittest.TestCase):
    def test_decision_is_canonical_and_accepted(self):
        block = LOG.split('## DEC-BBE-016', 1)[1]
        self.assertIn('ACCEPTED — OWNER-DIRECTED BILINGUAL LANGUAGE SCOPE', block)
        self.assertIn('Hindi and English', block)

    def test_registry_has_matching_decision(self):
        self.assertIn('| DEC-BBE-016 |', REG)
        self.assertIn('Seventeen owner decisions are recorded', REG)

    def test_bilingual_requirement_is_owner_approved(self):
        block = REQ.split('## 38. WREQ-UX-003', 1)[1]
        self.assertIn('WREQ-UX-003', block)
        self.assertIn('OWNER_APPROVED', block)
        self.assertIn('Contact, Address and Previous Work', block)

    def test_exact_copy_and_switcher_are_not_assumed(self):
        block = REQ.split('## 38. WREQ-UX-003', 1)[1]
        self.assertIn('default language', block)
        self.assertIn('switcher behavior', block)
        self.assertIn('Final copy and translations', block)

    def test_no_live_enquiry_processing_is_authorized(self):
        block = LOG.split('## DEC-BBE-016', 1)[1]
        self.assertIn('non-operational for real personal data', block)
        self.assertIn('production release', block)

    def test_workbook_and_packet_record_scope(self):
        self.assertIn('## 33. Bilingual Release-1 language decision', WB)
        self.assertIn('## 20. Bilingual Release-1 language decision', PACKET)

if __name__ == '__main__':
    unittest.main()

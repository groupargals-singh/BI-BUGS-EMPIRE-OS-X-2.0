import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQ = (ROOT / 'docs/MASTER_SPECIFICATION/31_WEBSITE_REQUIREMENTS.md').read_text(encoding='utf-8')
WB = (ROOT / 'docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md').read_text(encoding='utf-8')
PACKET = (ROOT / 'docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md').read_text(encoding='utf-8')
TESTS = (ROOT / 'docs/MASTER_SPECIFICATION/18_TESTING.md').read_text(encoding='utf-8')

class M120CustomerJourneyTaxonomyTests(unittest.TestCase):
    def test_bilingual_problem_categories_are_documented(self):
        block = REQ.split('## 39. WREQ-CJ-006', 1)[1].split('\n## ', 1)[0]
        for value in ('Termites / दीमक', 'Cockroaches / कॉकरोच', 'Rats or mice / चूहे', 'Mosquitoes / मच्छरों', 'Bed bugs / खटमल', 'Pipeline, drain or sewer', 'Multiple pest problems', 'Other / अन्य', 'Not sure'):
            self.assertIn(value, block)

    def test_taxonomy_is_not_a_service_promise(self):
        block = REQ.split('## 39. WREQ-CJ-006', 1)[1].split('\n## ', 1)[0]
        self.assertIn('does not claim that BI-BUGS offers every corresponding treatment', block)
        self.assertNotIn('Fertilizer / खad', block)

    def test_customer_journey_preserves_requiredness_and_location_choice(self):
        block = WB.split('## 35. M-120', 1)[1]
        for value in ('Required: Name, Mobile, Pest-control problem selection', 'Optional: Email, Message', 'Locality/address and current-location assistance: optional', 'permission is requested only after that action', 'manual route'):
            self.assertIn(value, block)

    def test_admin_and_submission_safety_boundaries(self):
        block = WB.split('## 35. M-120', 1)[1]
        self.assertIn('only by the owner inside the protected Admin Panel', block)
        self.assertIn('must not imply successful submission', block)
        self.assertIn('No live personal-data processing', PACKET)

    def test_test_plan_and_owner_packet_updated(self):
        self.assertIn('89.13 M-120', TESTS)
        self.assertIn('## 22. M-120', PACKET)

if __name__ == '__main__':
    unittest.main()

import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REQ=(ROOT/"docs/MASTER_SPECIFICATION/31_WEBSITE_REQUIREMENTS.md").read_text(encoding="utf-8")
WORKBOOK=(ROOT/"docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
DECISIONS=(ROOT/"docs/DECISIONS/DECISION_LOG.md").read_text(encoding="utf-8")
class EnquirySchemaRequirementsTests(unittest.TestCase):
 def test_owner_decision_and_six_fields(self):
  self.assertIn("DEC-BBE-014",DECISIONS)
  section=REQ.split("## 29. Owner-approved enquiry field inventory",1)[1]
  for field in ("Name","Mobile number","Email address","City/District","Pest-control problem","Message"): self.assertIn(field,section)
  self.assertIn("Email is optional",section)
 def test_owner_approved_requiredness_and_privacy_gate(self):
  self.assertIn("DEC-BBE-015",DECISIONS)
  section=REQ.split("## 36. WREQ-CJ-005",1)[1]
  for field in ("Name REQUIRED","Mobile number REQUIRED","Email OPTIONAL","City/District OPTIONAL","Pest-control problem REQUIRED","Message OPTIONAL"): self.assertIn(field,section)
  self.assertIn("No live collection/transmission",section)
  self.assertIn("REQUIRED — owner-approved by DEC-BBE-015",WORKBOOK)
 def test_live_processing_remains_blocked(self):
  section=REQ.split("## 29. Owner-approved enquiry field inventory",1)[1]
  self.assertIn("No personal-data collection/transmission/storage",section)
  self.assertIn("bibugspest24@gmail.com",section)
 def test_unapproved_fields_and_features_excluded(self):
  section=REQ.split("## 29. Owner-approved enquiry field inventory",1)[1]
  for term in ("photo/file upload","appointment","payment","WhatsApp","tracking"): self.assertIn(term,section)
 def test_responsive_direction_and_brand_boundary(self):
  section=REQ.split("## 30. WREQ-UX-001",1)[1]
  self.assertIn("mobile-first responsive",section)
  self.assertIn("do not invent logo",section)
  self.assertIn("WCAG 2.2 AA",section)
if __name__=="__main__": unittest.main()

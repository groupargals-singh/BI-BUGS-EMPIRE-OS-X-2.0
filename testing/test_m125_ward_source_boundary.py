import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SECURITY = (ROOT / "docs/MASTER_SPECIFICATION/35_LOCATION_CATALOGUE_AND_COVERAGE_GOVERNANCE.md").read_text(encoding="utf-8")
WORKBOOK = (ROOT / "docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md").read_text(encoding="utf-8")
PACKET = (ROOT / "docs/MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md").read_text(encoding="utf-8")


class M125WardSourceBoundaryTests(unittest.TestCase):
    def test_official_lgd_ward_report_is_identified(self):
        self.assertIn("https://lgdirectory.gov.in/viewWard.do", SECURITY)
        self.assertIn("LGD Codes of Wards", SECURITY)

    def test_captcha_is_an_explicit_no_bypass_boundary(self):
        self.assertIn("CAPTCHA", SECURITY)
        self.assertIn("Do not bypass the CAPTCHA", SECURITY)
        self.assertIn("Do not bypass the CAPTCHA", WORKBOOK)

    def test_napix_route_is_only_an_unverified_implementation_reference(self):
        self.assertIn("/wards/v1/page/{}", SECURITY)
        self.assertIn("not a verified publisher API contract", SECURITY)
        self.assertIn("authorized-developer API", SECURITY)

    def test_missing_credentials_and_no_ward_import_are_recorded(self):
        self.assertIn("NAPIX client credentials are not configured", SECURITY)
        self.assertIn("No Ward API call, Ward data import", SECURITY)
        self.assertIn("no ward dataset has been imported", WORKBOOK.lower())

    def test_owner_packet_does_not_request_reapproval_of_ward_direction(self):
        block = PACKET.split("## 27. M-125", 1)[1]
        self.assertIn("not being asked to re-approve", block)
        self.assertIn("no ward dataset has been imported", block.lower())


if __name__ == "__main__":
    unittest.main()

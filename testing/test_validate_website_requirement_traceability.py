import tempfile
import unittest
from pathlib import Path

from scripts.validate_website_requirement_traceability import validate

REQ = """# Requirements
## 1. Confirmed facts
| ID | Fact | Evidence |
|---|---|---|
| WREQ-C-001 | Fact | Source |
| WREQ-C-002 | Fact | Source |
| WREQ-C-003 | Fact | Source |
| WREQ-C-004 | Fact | Source |

## 2. Geographic selector
**Requirement ID:** `WREQ-GEO-001`
**Approval:** `OWNER_APPROVED`
**Acceptance criteria:** Observable.
**Dependencies:** OI-03.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
**Scope:** If a later owner-approved release.
**Priority:** DEFERRED FROM RELEASE 1 by DEC-BBE-011.
"""

def sitemap_requirement(status="OWNER_APPROVED"):
    return """## 28. Approved sitemap
**Requirement ID:** `WREQ-WEB-001`
**Approval:** `OWNER_APPROVED`
**Source:** DEC-BBE-011 and DEC-BBE-019
**Historically approved:** Contact, Address and Previous Work. Services was later added by DEC-BBE-019.
**Requirement statement:** Contact, Address, Previous Work and Services.
**Evidence:** evidence-backed.
**Address:** Near Railway Station, Manohar Nagar, Tussi Pura, Morena.
**Exclusions:** No unapproved Home, About, Service Areas.
**Acceptance criteria:** Observable.
**Dependencies:** DEC-BBE-011.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
"""


def requirement(rid, status, decision="DEC-BBE-007"):
    return f"""## 3. Requirement
**Requirement ID:** `{rid}`
**Approval:** `{status}`
**Source:** {decision}
**Acceptance criteria:** Observable.
**Dependencies:** OI-05.
**Lifecycle:** `{status}`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
""" + ("""
**Presence of an enquiry form** — DEC-BBE-007.
No field, requiredness, personal-data purpose is approved.
The form must not collect or transmit personal data before approvals.
This does not approve any specific personal data fields.
""" if rid == "WREQ-CJ-002" else "")


WB = """# Workbook
| Register ID | Group | Answer | Conversion | Current status |
|---|---|---|---|---|
""" + "\n".join(
    f"| OI-{n:02d} | " + ("Privacy handling" if n == 5 else "Staff workflow" if n == 6 else "Design/accessibility DEC-BBE-016" if n == 8 else "Group") + " | Pending | WREQ | " +
    ("PARTIALLY RESOLVED" if n <= 4 or n in (6, 8) else "OPEN") + " |"
    for n in range(1, 12)
) + "\n\nOI-00 — OWNER APPROVED — NEW_WEBSITE_BUILD\nprivacy handling workflow destination\n"

LOG = "\n".join(f"## DEC-BBE-{n:03d} — Decision" for n in range(1, 20))
REG = "| Decision ID | Title |\n|---|---|\n" + "\n".join(
    f"| DEC-BBE-{n:03d} | Decision |" for n in range(1, 20)
)


class WebsiteRequirementTraceabilityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.paths = [self.root / name for name in ("requirements.md", "workbook.md", "decisions.md", "registry.md")]
        self.write(REQ, WB, LOG, REG)

    def tearDown(self):
        self.temp.cleanup()

    def write(self, req, wb, log=LOG, reg=REG):
        if "WREQ-ID-001" not in req:
            req += """
## 31. Identity
**Requirement ID:** `WREQ-ID-001`
**Approval:** `OWNER_APPROVED`
**Source:** DEC-BBE-012
**Requirement statement:** Display BI-BUGS Pest Control Services Pvt Ltd as plain text.
**Acceptance criteria:** exact identity; plain text; do not invent logo or claims.
**Dependencies:** DEC-BBE-012; OI-01.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.

## 32. Contact
**Requirement ID:** `WREQ-CNT-001`
**Approval:** `OWNER_APPROVED`
**Source:** DEC-BBE-009 and DEC-BBE-012
**Requirement statement:** Display 7049967806, 7869120139 and bibugspest24@gmail.com; sole authorized enquiry handler is owner.
**Acceptance criteria:** exact supplied values; no response-time promise.
**Dependencies:** DEC-BBE-009; DEC-BBE-012; OI-03, OI-04, OI-06.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.

## 33. Address
**Requirement ID:** `WREQ-ADDR-001`
**Approval:** `OWNER_APPROVED`
**Source:** DEC-BBE-011 and DEC-BBE-012
**Requirement statement:** Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001.
**Acceptance criteria:** exact supplied text; no map pin; not a claim of service coverage.
**Dependencies:** DEC-BBE-011; DEC-BBE-012; OI-03.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.

## 34. Work Record
**Requirement ID:** `WREQ-WORK-001`
**Approval:** `OWNER_APPROVED`
**Source:** DEC-BBE-011 and DEC-BBE-012
**Requirement statement:** genuine completed work only, backed by owner-provided evidence and explicit publication approval; otherwise empty or withheld.
**Acceptance criteria:** no sample/fabricated entries; empty or withheld when no evidence.
**Dependencies:** DEC-BBE-011; DEC-BBE-012; OI-07.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
"""
        if "WREQ-DATA-001" not in req:
            req += """
## 35. Privacy proposal
**Requirement ID:** `WREQ-DATA-001`
**Status:** `PROPOSED — NOT OWNER APPROVED`
**Proposal:** No purpose, lawful basis, privacy wording, provider or processor is approved.
No personal-data collection/transmission until review and approval.
**Acceptance criteria:** no data before approvals.
**Dependencies:** OI-05; DEC-BBE-010.
**Lifecycle:** `PROPOSED`; `NOT OWNER APPROVED`, `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
"""
        if "WREQ-CJ-005" not in req:
            req += """
## 36. Owner-approved requiredness
**Requirement ID:** `WREQ-CJ-005`
**Approval:** `OWNER_APPROVED`
**Source:** DEC-BBE-015
**Owner-approved requiredness:** Name REQUIRED; Mobile number REQUIRED; Email OPTIONAL; City/District OPTIONAL; Pest-control problem REQUIRED; Message OPTIONAL.
No live collection/transmission until privacy review and approval.
**Acceptance criteria:** exactly six fields; requiredness matches DEC-BBE-015.
**Dependencies:** DEC-BBE-015; OI-04; OI-05; WREQ-CJ-004; WREQ-DATA-001.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
"""
        if "**Requirement ID:** `WREQ-UX-002`" not in req:
            req += """
## 37. Layout proposal
**Requirement ID:** `WREQ-UX-002`
**Status:** `PROPOSED — NOT OWNER APPROVED`
**Proposal:** Contact, Address and Previous Work; choose separate page routes or anchor-linked sections; Hindi and English scope is owner-approved under DEC-BBE-016; default language unresolved; no map.
**Acceptance criteria:** only three areas; responsive layout.
**Dependencies:** OI-07; OI-08; DEC-BBE-011.
**Lifecycle:** `PROPOSED`; `NOT OWNER APPROVED`, `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
"""
        if "**Requirement ID:** `WREQ-CJ-004`" not in req:
            req += """
## 29. Owner-approved enquiry fields
**Requirement ID:** `WREQ-CJ-004`
**Approval:** `OWNER_APPROVED`
**Source:** DEC-BBE-014
**Acceptance criteria:** Name; Mobile number; Email address (optional); City/District; Pest-control problem; Message.
At the time DEC-BBE-014 was recorded, requiredness for the other five fields was intentionally unspecified; DEC-BBE-015 later sets that requiredness explicitly.
No personal-data collection/transmission/storage is authorized.
Destination bibugspest24@gmail.com.
No address, photo/file upload, appointment date, payment, WhatsApp or tracking fields.
**Dependencies:** DEC-BBE-014.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.

## 30. Responsive design
**Requirement ID:** `WREQ-UX-001`
**Approval:** `OWNER_APPROVED`
**Source:** DEC-BBE-014
**Requirement statement:** modern, professional, mobile-first responsive design.
**Acceptance criteria:** keyboard; visible focus; readable contrast; WCAG 2.2 AA.
Do not invent logo or brand assets.
**Dependencies:** DEC-BBE-014.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
"""
        if "**Requirement ID:** `WREQ-UX-003`" not in req:
            req += """
## 38. Bilingual language scope
**Requirement ID:** `WREQ-UX-003`
**Approval:** `OWNER_APPROVED`
**Source:** DEC-BBE-016
**Requirement statement:** Hindi and English for Contact, Address and Previous Work.
**Acceptance criteria:** both languages; equivalent facts; editorial review; keyboard-operable switcher when designed.
**Dependencies:** DEC-BBE-016; OI-01; OI-08.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
**Open details:** final copy, default language and switcher behavior remain open.
"""
        if "WREQ-CJ-006" not in req:
            req += """
## 39. **WREQ-CJ-006 — Selectable pest problem**
**Approval:** `OWNER_APPROVED`
**Acceptance criteria:** selectable problem; requiredness matches DEC-BBE-015.
**Dependencies:** DEC-BBE-017; WREQ-DATA-001.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.

## 40. **WREQ-GEO-002 — Location hierarchy**
**Approval:** `OWNER_APPROVED`
**Acceptance criteria:** State → District → Tehsil → Ward; permission-based location; manual fallback.
**Dependencies:** DEC-BBE-017; WREQ-DATA-001.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.

## 41. **WREQ-ADM-001 — Owner Admin Panel**
**Approval:** `OWNER_APPROVED`
**Acceptance criteria:** owner-only User ID/password; prior-customer lookup.
**Dependencies:** DEC-BBE-017; WREQ-DATA-001.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.

## 42. **WREQ-SEC-001 — Security design**
**Approval:** `OWNER_APPROVED`
**Acceptance criteria:** controls map to threats and tests.
**Dependencies:** DEC-BBE-017; WREQ-ADM-001; WREQ-DATA-001.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
"""
        if "WREQ-SRV-001" not in req:
            req += """
## 45. Services experience
**Requirement ID:** `WREQ-SRV-001`
**Approval:** `OWNER_APPROVED`
**Requirement statement:** DEC-BBE-019 Services experience for owner-verified services in Hindi and English.
**Acceptance criteria:** capability; evidence; safety/compliance; geographic availability; bilingual copy; accessible motion and 3D fallback.
**Dependencies:** DEC-BBE-019; DEC-BBE-008.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
**Publication boundary:** 113-row internal candidate catalogue is not public; owner approves each service.
"""
        for path, content in zip(self.paths, (req, wb, log, reg)):
            path.write_text(content, encoding="utf-8")

    def run_validator(self):
        return validate(*self.paths)

    def test_valid_baseline_passes(self):
        self.write(REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") +
                   requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement(), WB)
        self.assertEqual(self.run_validator()["status"], "PASS")

    def test_geographic_selector_is_deferred_from_release_one(self):
        altered = REQ.replace("DEFERRED FROM RELEASE 1 by DEC-BBE-011.", "ACTIVE IN RELEASE 1.")
        self.write(altered + requirement("WREQ-CJ-002", "OWNER_APPROVED") +
                   requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement(), WB)
        with self.assertRaisesRegex(ValueError, "release-1 deferral boundary"):
            self.run_validator()

    def test_historical_sitemap_requires_dec_bbe_011_and_services_amendment(self):
        valid = REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") + requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement()
        altered = valid.replace("Contact, Address, Previous Work and Services.", "Contact, Address and Previous Work.").replace("Services was later added by DEC-BBE-019.", "The new experience was later added.")
        self.write(altered, WB)
        with self.assertRaisesRegex(ValueError, "approved-sitemap boundary"):
            self.run_validator()

    def test_missing_owner_input_fails(self):
        self.write(REQ, WB.replace("| OI-11 |", "| OI-10 |", 1))
        with self.assertRaisesRegex(ValueError, "owner-input register"):
            self.run_validator()

    def test_duplicate_requirement_fails(self):
        self.write(REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") * 2 +
                   requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement(), WB)
        with self.assertRaisesRegex(ValueError, "duplicate detailed"):
            self.run_validator()

    def test_proposed_requirement_cannot_be_approved(self):
        self.write(REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") +
                   requirement("WREQ-CJ-003", "OWNER_APPROVED"), WB)
        with self.assertRaisesRegex(ValueError, "must remain proposed"):
            self.run_validator()

    def test_missing_decision_reference_fails(self):
        self.write(REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED", "DEC-BBE-999") +
                   requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement(), WB)
        with self.assertRaisesRegex(ValueError, "missing decisions"):
            self.run_validator()



    def test_form_presence_approval_does_not_approve_personal_data_fields(self):
        valid = REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") + requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement()
        altered = valid.replace("No field, requiredness, personal-data purpose", "Specific personal data fields are OWNER_APPROVED")
        self.write(altered, WB)
        with self.assertRaisesRegex(ValueError, "form-presence-only boundary"):
            self.run_validator()


    def test_validator_rejects_explicit_approval_of_form_fields(self):
        valid = REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") + requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement()
        altered = valid.replace(
            "This does not approve any specific personal data fields.",
            "This does not approve any specific personal data fields. Form fields are OWNER_APPROVED.",
        )
        self.write(altered, WB)
        with self.assertRaisesRegex(ValueError, "must not approve form fields"):
            self.run_validator()

    def test_owner_approved_form_must_remain_unimplemented_unreleased(self):
        valid = REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") + requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement()
        altered = valid.replace("NOT IMPLEMENTED", "IMPLEMENTED", 1)
        self.write(altered, WB)
        with self.assertRaisesRegex(ValueError, "missing required marker"):
            self.run_validator()

    def test_open_privacy_and_staff_workflow_gates_cannot_be_closed(self):
        altered = WB.replace("| OI-05 | Privacy handling | Pending | WREQ | OPEN |", "| OI-05 | Privacy handling | Pending | WREQ | RESOLVED |")
        self.write(REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") +
                   requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement(), altered)
        with self.assertRaisesRegex(ValueError, "OI-05 must remain open"):
            self.run_validator()

    def test_public_contact_requirement_is_exact_and_owner_only(self):
        valid = REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") + requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement()
        self.write(valid, WB)
        self.assertEqual(self.run_validator()["status"], "PASS")
        self.paths[0].write_text(self.paths[0].read_text().replace("7049967806", "9999999999"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "WREQ-CNT-001 missing contact boundary"):
            self.run_validator()

    def test_address_requirement_rejects_inferred_map_or_coverage(self):
        valid = REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") + requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement()
        self.write(valid, WB)
        self.paths[0].write_text(self.paths[0].read_text().replace("no map pin", "map pin is approved"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "WREQ-ADDR-001 missing address boundary"):
            self.run_validator()

    def test_work_record_requires_evidence_and_empty_state(self):
        valid = REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") + requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement()
        self.write(valid, WB)
        self.paths[0].write_text(self.paths[0].read_text().replace("owner-provided evidence", "unverified example"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "WREQ-WORK-001 missing portfolio evidence boundary"):
            self.run_validator()

    def test_identity_must_not_gain_unapproved_brand_claims(self):
        valid = REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") + requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement()
        self.write(valid, WB)
        self.paths[0].write_text(self.paths[0].read_text().replace("do not invent", "approved logo"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "WREQ-ID-001 missing identity boundary"):
            self.run_validator()


    def test_privacy_processing_proposal_cannot_be_silently_approved(self):
        valid = REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") + requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement()
        self.write(valid, WB)
        self.paths[0].write_text(self.paths[0].read_text().replace("PROPOSED — NOT OWNER APPROVED", "OWNER_APPROVED"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "WREQ-DATA-001 must remain proposed"):
            self.run_validator()


    def test_owner_approved_field_requiredness_cannot_drift(self):
        valid = REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") + requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement()
        self.write(valid, WB)
        content = self.paths[0].read_text()
        before, target = content.split("## 36. Owner-approved requiredness", 1)
        target = target.replace("Name REQUIRED", "Name OPTIONAL", 1)
        self.paths[0].write_text(before + "## 36. Owner-approved requiredness" + target, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "WREQ-CJ-005 missing owner-approved requiredness boundary"):
            self.run_validator()

    def test_layout_proposal_cannot_be_silently_approved(self):
        valid = REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") + requirement("WREQ-CJ-003", "PROPOSED") + sitemap_requirement()
        self.write(valid, WB)
        content = self.paths[0].read_text()
        before, target = content.split("## 37. Layout proposal", 1)
        target = target.replace("PROPOSED — NOT OWNER APPROVED", "OWNER_APPROVED", 1)
        self.paths[0].write_text(before + "## 37. Layout proposal" + target, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "WREQ-UX-002 must remain proposed"):
            self.run_validator()


if __name__ == "__main__":
    unittest.main()

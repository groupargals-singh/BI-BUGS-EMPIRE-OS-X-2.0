#!/usr/bin/env python3
"""Validate BI-BUGS website requirement IDs and owner-approval boundaries."""
import argparse
import json
import re
from pathlib import Path
T = chr(96)

ROOT = Path(__file__).resolve().parents[1]
REQ = ROOT / "docs/MASTER_SPECIFICATION/31_WEBSITE_REQUIREMENTS.md"
WB = ROOT / "docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md"
LOG = ROOT / "docs/DECISIONS/DECISION_LOG.md"
REG = ROOT / "docs/MASTER_SPECIFICATION/25_DECISION_REGISTRY.md"


def validate(req_path=REQ, wb_path=WB, log_path=LOG, reg_path=REG):
    req, wb, log, reg = [p.read_text(encoding="utf-8") for p in (req_path, wb_path, log_path, reg_path)]
    errors = []
    facts = re.findall(r"^\|\s*(WREQ-C-\d{3})\s*\|", req, re.M)
    sections = re.split(r"(?=^##\s+\d+\.\s)", req, flags=re.M)
    defined = {}
    for section in sections:
        match = re.search(r"\*\*Requirement ID:\*\*\s*`(WREQ-[A-Z]+-\d{3})`", section)
        match = match or re.search(r"\*\*(WREQ-[A-Z]+-\d{3})\s+—", section)
        if match:
            rid = match.group(1)
            if rid in defined:
                errors.append(f"duplicate detailed requirement: {rid}")
            defined[rid] = section

    expected_facts = {f"WREQ-C-{n:03d}" for n in range(1, 5)}
    if set(facts) != expected_facts or len(facts) != len(set(facts)):
        errors.append("confirmed-fact IDs must be exactly WREQ-C-001 through WREQ-C-004, without duplicates")
    expected_detailed = {"WREQ-GEO-001", "WREQ-CJ-002", "WREQ-CJ-003", "WREQ-CJ-004", "WREQ-UX-001", "WREQ-WEB-001", "WREQ-ID-001", "WREQ-CNT-001", "WREQ-ADDR-001", "WREQ-WORK-001", "WREQ-DATA-001", "WREQ-CJ-005", "WREQ-UX-002", "WREQ-UX-003", "WREQ-CJ-006", "WREQ-GEO-002", "WREQ-ADM-001", "WREQ-SEC-001", "WREQ-SRV-001"}
    if set(defined) != expected_detailed:
        errors.append(f"detailed requirement IDs mismatch: found {sorted(defined)}")

    approved = []
    for rid in ("WREQ-GEO-001", "WREQ-CJ-002", "WREQ-CJ-004", "WREQ-UX-001", "WREQ-WEB-001", "WREQ-ID-001", "WREQ-CNT-001", "WREQ-ADDR-001", "WREQ-WORK-001", "WREQ-CJ-005", "WREQ-UX-003", "WREQ-CJ-006", "WREQ-GEO-002", "WREQ-ADM-001", "WREQ-SEC-001", "WREQ-SRV-001"):
        block = defined.get(rid, "")
        for marker in ("**Approval:** `OWNER_APPROVED`", "**Acceptance criteria:**", "**Dependencies:**", "**Lifecycle:**", "NOT IMPLEMENTED", "NOT TESTED", "NOT RELEASED"):
            if marker not in block:
                errors.append(f"{rid} missing required marker: {marker}")
        approved.append(rid)

    geo = defined.get("WREQ-GEO-001", "")
    for marker in ("DEFERRED FROM RELEASE 1", "DEC-BBE-011", "later owner-approved release"):
        if marker not in geo:
            errors.append(f"WREQ-GEO-001 missing release-1 deferral boundary: {marker}")

    # DEC-BBE-007 approves form presence only, never the form schema or processing.
    form_presence = defined.get("WREQ-CJ-002", "")
    for marker in (
        "DEC-BBE-007",
        "enquiry form",
        "No field, requiredness, personal-data purpose",
        "must not collect or transmit personal data",
        "does not approve any specific personal data fields",
    ):
        if marker not in form_presence:
            errors.append(f"WREQ-CJ-002 missing form-presence-only boundary: {marker}")
    if "WREQ-CJ-002" in form_presence and re.search(r"(?i)(?:form fields|personal data fields|schema)\s+(?:are|is)\s+OWNER_APPROVED", form_presence):
        errors.append("WREQ-CJ-002 must not approve form fields or personal-data schema")

    sitemap = defined.get("WREQ-WEB-001", "")
    for marker in (
        "DEC-BBE-011",
        "Historically approved",
        "Contact",
        "Address",
        "Previous Work",
        "DEC-BBE-019",
        "Services",
        "evidence-backed",
        "Near Railway Station, Manohar Nagar, Tussi Pura, Morena",
        "NOT IMPLEMENTED",
        "NOT TESTED",
        "NOT RELEASED",
    ):
        if marker not in sitemap:
            errors.append(f"WREQ-WEB-001 missing approved-sitemap boundary: {marker}")
    if "DEC-BBE-011" not in sitemap or "DEC-BBE-019" not in sitemap:
        errors.append("WREQ-WEB-001 must retain DEC-BBE-011 history and reference DEC-BBE-019 amendment")

    services = defined.get("WREQ-SRV-001", "")
    for marker in ("DEC-BBE-019", "Services experience", "owner", "113-row internal candidate catalogue", "capability", "evidence", "safety/compliance", "geographic availability", "bilingual", "DEC-BBE-008", "NOT IMPLEMENTED", "NOT TESTED", "NOT RELEASED"):
        if marker.lower() not in services.lower():
            errors.append(f"WREQ-SRV-001 missing services/publication boundary: {marker}")
    if "OWNER_APPROVED" not in services:
        errors.append("WREQ-SRV-001 must record owner approval of the Services scope direction")

    proposal = defined.get("WREQ-CJ-003", "")
    if "PROPOSED" not in proposal or "OWNER_APPROVED" in proposal:
        errors.append("WREQ-CJ-003 must remain proposed and not owner-approved")

    data_proposal = defined.get("WREQ-DATA-001", "")
    for marker in ("PROPOSED", "NOT OWNER APPROVED", "No purpose", "lawful basis", "privacy wording", "provider", "processor", "No personal-data collection/transmission"):
        if marker.lower() not in data_proposal.lower():
            errors.append(f"WREQ-DATA-001 missing proposed privacy boundary: {marker}")
    if "OWNER_APPROVED" in data_proposal:
        errors.append("WREQ-DATA-001 must remain proposed and not owner-approved")

    validation_proposal = defined.get("WREQ-CJ-005", "")
    for marker in ("DEC-BBE-015", "**Approval:** "+T+"OWNER_APPROVED"+T, "Name REQUIRED", "Mobile number REQUIRED", "Email OPTIONAL", "City/District OPTIONAL", "Pest-control problem REQUIRED", "Message OPTIONAL", "No live collection/transmission", "NOT IMPLEMENTED", "NOT TESTED", "NOT RELEASED"):
        if marker.lower() not in validation_proposal.lower():
            errors.append(f"WREQ-CJ-005 missing owner-approved requiredness boundary: {marker}")
    if "PROPOSED" in validation_proposal or "NOT OWNER APPROVED" in validation_proposal:
        errors.append("WREQ-CJ-005 requiredness must remain owner-approved; only detailed validation is proposed")

    layout_proposal = defined.get("WREQ-UX-002", "")
    for marker in ("PROPOSED", "NOT OWNER APPROVED", "Contact", "Address", "Previous Work", "separate page routes", "anchor-linked sections", "Hindi and English scope is owner-approved", "default language", "map", "NOT IMPLEMENTED", "NOT TESTED", "NOT RELEASED"):
        if marker.lower() not in layout_proposal.lower():
            errors.append(f"WREQ-UX-002 missing proposed layout boundary: {marker}")
    if "OWNER_APPROVED" in layout_proposal:
        errors.append("WREQ-UX-002 must remain proposed and not owner-approved")

    approved_form = defined.get("WREQ-CJ-004", "")
    for marker in ("DEC-BBE-014", "Name", "Mobile number", "Email address (optional)", "City/District", "Pest-control problem", "Message", "At the time DEC-BBE-014 was recorded", "DEC-BBE-015 later sets that requiredness explicitly", "No personal-data collection/transmission/storage", "bibugspest24@gmail.com"):
        if marker not in approved_form:
            errors.append(f"WREQ-CJ-004 missing owner-approved field/privacy boundary: {marker}")
    if "OWNER_APPROVED" not in approved_form:
        errors.append("WREQ-CJ-004 must record owner approval of the field inventory")
    for marker in ("address", "photo/file upload", "appointment date", "payment", "WhatsApp", "tracking"):
        if marker.lower() not in approved_form.lower():
            errors.append(f"WREQ-CJ-004 missing exclusion: {marker}")

    design = defined.get("WREQ-UX-001", "")
    for marker in ("DEC-BBE-014", "modern, professional, mobile-first responsive", "keyboard", "visible focus", "readable contrast", "WCAG 2.2 AA", "do not invent logo", "NOT IMPLEMENTED", "NOT TESTED", "NOT RELEASED"):
        if marker.lower() not in design.lower():
            errors.append(f"WREQ-UX-001 missing design boundary: {marker}")

    identity = defined.get("WREQ-ID-001", "")
    for marker in ("DEC-BBE-012", "BI-BUGS Pest Control Services Pvt Ltd", "plain text", "do not invent", "NOT IMPLEMENTED", "NOT TESTED", "NOT RELEASED"):
        if marker.lower() not in identity.lower():
            errors.append(f"WREQ-ID-001 missing identity boundary: {marker}")

    contact = defined.get("WREQ-CNT-001", "")
    for marker in ("DEC-BBE-009", "DEC-BBE-012", "7049967806", "7869120139", "bibugspest24@gmail.com", "sole authorized enquiry handler", "no response-time", "NOT IMPLEMENTED", "NOT TESTED", "NOT RELEASED"):
        if marker.lower() not in contact.lower():
            errors.append(f"WREQ-CNT-001 missing contact boundary: {marker}")

    address = defined.get("WREQ-ADDR-001", "")
    for marker in ("DEC-BBE-011", "DEC-BBE-012", "Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001", "no map pin", "not a claim of service coverage", "NOT IMPLEMENTED", "NOT TESTED", "NOT RELEASED"):
        if marker.lower() not in address.lower():
            errors.append(f"WREQ-ADDR-001 missing address boundary: {marker}")

    work = defined.get("WREQ-WORK-001", "")
    for marker in ("DEC-BBE-011", "DEC-BBE-012", "genuine completed", "owner-provided evidence", "explicit publication approval", "empty or withheld", "no sample/fabricated", "NOT IMPLEMENTED", "NOT TESTED", "NOT RELEASED"):
        if marker.lower() not in work.lower():
            errors.append(f"WREQ-WORK-001 missing portfolio evidence boundary: {marker}")

    log_ids = set(re.findall(r"^##\s+(DEC-BBE-\d{3})\s+—", log, re.M))
    reg_ids = set(re.findall(r"^\|\s*(DEC-BBE-\d{3})\s*\|", reg, re.M))
    if log_ids != reg_ids:
        errors.append("canonical decision log and decision registry IDs do not match")
    if "DEC-BBE-015" not in log_ids:
        errors.append("DEC-BBE-015 owner approval is missing")
    refs = set(re.findall(r"DEC-BBE-\d{3}", " ".join(defined.values())))
    if refs - log_ids:
        errors.append(f"requirement refers to missing decisions: {sorted(refs-log_ids)}")
    if "DEC-BBE-007" not in defined.get("WREQ-CJ-002", ""):
        errors.append("WREQ-CJ-002 must reference DEC-BBE-007")
    if "DEC-BBE-011" not in defined.get("WREQ-WEB-001", ""):
        errors.append("WREQ-WEB-001 must reference DEC-BBE-011")

    rows = re.findall(r"^\|\s*(OI-\d{2})\s*\|([^\n]*)", wb, re.M)
    oi_ids = [rid for rid, _ in rows]
    expected_oi = {f"OI-{n:02d}" for n in range(1, 12)}
    if set(oi_ids) != expected_oi or len(oi_ids) != len(set(oi_ids)):
        errors.append("owner-input register must contain each OI-01 through OI-11 exactly once")
    status = dict(rows)
    for rid in ("OI-01", "OI-02", "OI-03", "OI-04"):
        if rid in status and "PARTIALLY RESOLVED" not in status[rid]:
            errors.append(f"{rid} must remain partially resolved")
    for n in (5, 7, 9, 10, 11):
        rid = f"OI-{n:02d}"
        if rid in status and "OPEN" not in status[rid]:
            errors.append(f"{rid} must remain open")
    if "OI-08" in status and "PARTIALLY RESOLVED" not in status["OI-08"]:
        errors.append("OI-08 must be partially resolved after DEC-BBE-016 bilingual language approval; layout/switcher/accessibility details remain open")
    if "OI-08" in status and "DEC-BBE-016" not in status["OI-08"]:
        errors.append("OI-08 must reference DEC-BBE-016 for the approved Hindi/English scope")
    if "OI-06" in status and "PARTIALLY RESOLVED" not in status["OI-06"]:
        errors.append("OI-06 must be partially resolved after DEC-BBE-009; privacy and secure workflow gates remain")
    for rid in ("OI-05", "OI-06"):
        if rid in status and not any(term in status[rid] for term in ("privacy", "handling", "workflow", "destination")):
            errors.append(f"{rid} must retain its privacy/handling dependency")
    if "OI-00" not in wb or "OWNER APPROVED — NEW_WEBSITE_BUILD" not in wb:
        errors.append("resolved OI-00 new-build decision is missing")

    if errors:
        raise ValueError("; ".join(errors))
    return {
        "status": "PASS",
        "confirmed_facts": sorted(facts),
        "detailed_requirements": sorted(defined),
        "owner_approved_detailed_requirements": sorted(approved),
        "owner_approved_requirement_count": len(approved),
        "historical_proposal_count": 1,
        "current_proposal_count": 2,
        "new_owner_approved_requirements": ["WREQ-UX-003", "WREQ-CJ-006", "WREQ-GEO-002", "WREQ-ADM-001", "WREQ-SEC-001", "WREQ-SRV-001"],
        "proposed_requirement": ["WREQ-CJ-003", "WREQ-DATA-001", "WREQ-UX-002"],
        "owner_input_groups": len(oi_ids),
        "open_owner_input_groups": 5,
        "decision_ids": sorted(log_ids),
        "requirement_decision_references": sorted(refs),
        "boundary": "Integrity check only; not owner approval or implementation evidence."
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--requirements", type=Path, default=REQ)
    p.add_argument("--workbook", type=Path, default=WB)
    p.add_argument("--decisions", type=Path, default=LOG)
    p.add_argument("--decision-registry", type=Path, default=REG)
    a = p.parse_args()
    try:
        result = validate(a.requirements, a.workbook, a.decisions, a.decision_registry)
    except (OSError, ValueError) as exc:
        print("Website requirement traceability validation: FAIL")
        print(exc)
        return 1
    print("Website requirement traceability validation: PASS")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

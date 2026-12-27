# BI-BUGS EMPIRE OS-X 2.0 Documentation

**Status:** Documentation index; implementation claims require separate evidence.

## Canonical architecture
- `MASTER_SPECIFICATION/00_MASTER_INDEX.md` — master specification index.
- `MASTER_SPECIFICATION/99_PROJECT_PROGRESS.md` — current milestone and evidence ledger.
- `MASTER_SPECIFICATION/03_MASTER_BLUEPRINT.md` and `07_PROJECT_STRUCTURE.md` — system blueprint and repository layout.
- `MASTER_SPECIFICATION/15_SECURITY.md` — security architecture.
- `MASTER_SPECIFICATION/18_TESTING.md` — testing architecture (draft for review; implementation not started).
- `MASTER_SPECIFICATION/19_PROJECT_MEMORY.md` — project-memory architecture (draft for review).

## BI-BUGS website requirements
- `MASTER_SPECIFICATION/31_WEBSITE_REQUIREMENTS.md` — confirmed scope, candidate customer journey, unknown requirements, and requirements-capture baseline. Details remain draft until BI-BUGS owner review.
- `MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md` — owner-input checklist for official site/new-build decision, brand, approved services/content, contact, customer journey, staff workflow, sitemap, design, and operations.
- `MASTER_SPECIFICATION/33_LIFECYCLE_STATUS_STANDARD.md` — backward-compatible lifecycle metadata policy and audit rules.
- `MASTER_SPECIFICATION/34_CROSS_DOCUMENT_TRACEABILITY_AUDIT.md` — cross-document semantic findings and remaining traceability gates.
- `MASTER_SPECIFICATION/35_LOCATION_CATALOGUE_AND_COVERAGE_GOVERNANCE.md` and `LOCATION_AREA_REGISTER.json` — owner-selected areas and location/service-coverage separation.
- `MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md` — consolidated owner decisions, remaining approval inputs, conservative proposed defaults and documentation acceptance evidence; proposals are not approvals.
- `MASTER_SPECIFICATION/data/README.md` — imported LGD State/UT/district hierarchy, UN M49 country/area catalogue, GeoNames populated-place index, source attribution and limitations.
- `scripts/validate_website_source_gate.py` — read-only owner website-source decision gate; use `--strict` in pre-implementation checks.


- `MASTER_SPECIFICATION/DOCUMENTATION_COMPLETION_MATRIX.md` — document-by-document review and completion checklist for Documentation Phase 1.

## Supporting records
- `DECISIONS/DECISION_LOG.md` — decision record entry point.
- `PROJECT_MEMORY/PROJECT_MEMORY.md` and `FEATURE_MEMORY.md` — project and feature notes.
- `ROADMAP/MASTER_ROADMAP.md` and `PHASES.md` — planning views.
- `RULES/` and `STANDARDS/` — concise engineering rules and conventions.

## Working rule
Update canonical specifications first, then link supporting summaries to them. Do not duplicate conflicting sources of truth. Record test commands, revision, outcomes, and evidence before changing status to verified. Never store credentials in documentation.

## BI-BUGS scope boundary

The active product scope is the BI-BUGS Pest Control Services website and owner-approved supporting workflows. Architecture documents, optional capabilities, and future roadmap items are not approval to implement them. The current frontend is a limited static preview; backend/API/database/business workflows and production deployment are not verified.

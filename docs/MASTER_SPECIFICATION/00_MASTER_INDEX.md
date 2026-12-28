# BI-BUGS-EMPIRE-OS-X-2.0
# MASTER SPECIFICATION — INDEX

**Document ID:** BBEOSX-MS-00  
**Document Type:** Master Index  
**Project:** BI-BUGS-EMPIRE-OS-X-2.0  
**Specification status:** DRAFT FOR REVIEW — MASTER INDEX; OWNER ACCEPTANCE PENDING
**Implementation status:** NOT STARTED — documentation index only
**Testing status:** DOCUMENTATION LINK AND STRUCTURE CHECKS — SEE PROJECT PROGRESS
**Production status:** NOT APPLICABLE — documentation control
**Authority:** Master Project Documentation  
**Version:** 1.0.0

---

## 1. PURPOSE

This document is the central index of the complete
BI-BUGS-EMPIRE-OS-X-2.0 project.

It defines where the project's authoritative specifications,
rules, architecture documents, registries, memory, decisions,
roadmap, and progress records are maintained.

No major project component should be considered complete
unless it is represented in the appropriate documentation,
registry, implementation, and verification records.

**Historical status clarification (working-copy audit, 2026-10-11):** Numbered specifications 00–30 were present at that audit. Specifications 19–30 were expanded drafts awaiting owner review; specification 18 remained under review. A specification being present or marked ACTIVE/DONE does not prove application implementation, successful tests, deployment, or production readiness. The repository inventory found documentation and `.gitkeep` placeholders only outside the documentation tree; implementation status remains NOT VERIFIED.

**Current additions (updated 2026-12-27):** Specifications 31 and 32 record the BI-BUGS Pest Control Services website requirements baseline and owner-input discovery workbook. The owner confirmed a new official website build (DEC-BBE-002); this resolves only the source route, not remaining content, journey, privacy, or release approvals. Specification 25 inventories nineteen canonical owner decisions, including DEC-BBE-008 fertilizer/khad-bhandar exclusion, DEC-BBE-009 sole-owner enquiry authority, DEC-BBE-010 long-term retention preference, and DEC-BBE-011 original Contact/Address/Previous Work sitemap, amended by DEC-BBE-019 to add Services; a read-only integrity validator checks the canonical decision log and registry; the website-requirement traceability validator checks WREQ definitions, owner-input states, decision references and release-1 sitemap boundaries; a Markdown integrity validator checks relative links and fenced code across Markdown files; Specification 33 defines lifecycle status metadata; Specification 34 records cross-document findings. Specification 35 governs location catalogue and coverage. Reference data now includes direct LGD State/UT/district hierarchy, UN M49 country/area entries, GeoNames populated places, a 2026-12-08 archived ULB source snapshot, the complete 353,197-row official OGD LGD Local Bodies API snapshot, urban-only ULB extraction, OGD District-code audit, and GeoNames exact/fuzzy review-only candidate inventories. See `data/README.md` and Milestones 80–85 in `99_PROJECT_PROGRESS.md`. All candidate crosswalks and service coverage remain unassigned/unapproved unless independently verified and owner-approved. WREQ-WEB-001 preserves the historical DEC-BBE-011 Contact/Address/Previous Work baseline; DEC-BBE-019 / WREQ-SRV-001 adds the public Services experience; DEC-BBE-014 adds owner-approved WREQ-CJ-004 form fields and WREQ-UX-001 responsive design direction; DEC-BBE-015 approves WREQ-CJ-005 requiredness (Name/Mobile/Pest-control problem required; Email/City-District/Message optional); M-107 decomposes DEC-BBE-009/-011/-012 into WREQ-ID-001, WREQ-CNT-001, WREQ-ADDR-001 and WREQ-WORK-001; M-108 records a proposed privacy/data-flow design with no processing approval; M-109 records the requiredness/validation matrix; DEC-BBE-017 later approves Name/mobile/message validation direction and selectable problem choices, while residual validation details remain open; M-110 records a proposed Release-1 page/layout structure with route/layout choices unresolved; DEC-BBE-016 later approves Hindi/English scope, while default/switcher behavior remains open; M-112 records a STRIDE-oriented enquiry threat model and future synthetic-data security test plan, with no live processing approval; M-113 records a proposed manual owner-only enquiry lifecycle and future tests, without authorizing workflow implementation; M-114 adds English/Hindi draft alternatives; M-118 later records bilingual scope; M-119 adds the owner-approved amended enquiry/location/Admin/security requirements; Documentation Phase 1 is formally accepted and closed under DEC-BBE-013; Phase 2 is formally CLOSED at 100% under DEC-BBE-018 / M-131; Phase 3 UI/UX design is active: four public experiences (Services, Contact, Address, Previous Work), premium 3D/immersive visual direction and per-service publication gates are documented; coding waits for complete documentation acceptance.

---

## 2. PROJECT PRINCIPLE

BI-BUGS-EMPIRE-OS-X-2.0 is the digital platform for BI-BUGS Pest
Control Services Pvt Ltd. The primary product is its pest-control
services website and the connected business workflows required
to support customer enquiries and company operations.

Modularity, scalability, security, maintainability, testing, AI,
automation, and infrastructure are supporting design capabilities.
They must serve the BI-BUGS Pest Control Services purpose and must
not silently expand the project into unrelated products or industries.

The project must be developed systematically.

No major subsystem should be skipped merely to move faster.

---

## 3. DOCUMENT AUTHORITY

### Normative authority hierarchy

For requirements and policy conflicts, use this order:

1. Engineering Constitution (`02_ENGINEERING_CONSTITUTION.md`) — canonical normative constitution.
2. Master Constitution entry point (`docs/MASTER_SYSTEM/MASTER_CONSTITUTION.md`) — supporting summary only; it explicitly does not replace the canonical constitution.
3. Master Blueprint and approved system architecture.
4. Approved architecture decisions recorded in the Decision Log, provided they do not violate a higher-level constitution or security rule.
5. Domain architecture specifications and the Engineering, Security, and AI Rules.
6. Technical standards and documented interface/data contracts.
7. Registries, project memory, roadmap, and progress records, each within its defined scope.

A lower-level document or implementation must not silently override a higher-level requirement. If two requirements at the same level conflict, preserve both claims, record the conflict and evidence in the Decision Log, and obtain an authorized resolution before implementation.

### Evidence is not authority

Implementation code, test results, runtime observations, and production telemetry are evidence of actual behavior; they are not policy documents and do not automatically authorize behavior that violates the hierarchy above. A test failure or operational observation must be recorded and addressed rather than used to silently rewrite requirements. Completion claims must cite the relevant revision and verification evidence.

---

# 4. MASTER SPECIFICATION MAP

## 00 — MASTER INDEX

`00_MASTER_INDEX.md`

Central map of the complete project specification.

---

## 01 — PROJECT VISION

`01_PROJECT_VISION.md`

Defines:

- Project purpose
- Long-term vision
- Core objectives
- User/business goals
- Major capabilities
- Success criteria
- Non-goals
- Long-term direction

---

## 02 — ENGINEERING CONSTITUTION

`02_ENGINEERING_CONSTITUTION.md`

Defines the fundamental engineering principles,
non-negotiable constraints, authority hierarchy,
quality requirements, safety requirements, and
development philosophy.

---

## 03 — MASTER BLUEPRINT

`03_MASTER_BLUEPRINT.md`

Defines the complete high-level system blueprint,
major subsystems, relationships, dependencies,
and evolution model.

---

## 04 — DIGITAL DNA SYSTEM

`04_DIGITAL_DNA_SYSTEM.md`

Defines the project's reusable identity, conventions,
metadata, component identity, configuration principles,
and system-wide structural DNA.

---

## 05 — LIVING BLUEPRINT SYSTEM

`05_LIVING_BLUEPRINT_SYSTEM.md`

Defines how architecture and documentation evolve
without losing historical decisions, compatibility,
traceability, or system integrity.

---

## 06 — ENGINEERING RULES

`06_ENGINEERING_RULES.md`

Defines mandatory engineering rules for development,
architecture, quality, maintainability, and change control.

---

## 07 — PROJECT STRUCTURE

`07_PROJECT_STRUCTURE.md`

Defines the complete repository structure and the
responsibility of each major project area.

---

## 08 — FOLDER ARCHITECTURE

`08_FOLDER_ARCHITECTURE.md`

Defines folder hierarchy, ownership, boundaries,
allowed dependencies, and folder-level rules.

---

## 09 — DATABASE ARCHITECTURE

`09_DATABASE_ARCHITECTURE.md`

Defines database strategy, data domains, schemas,
relationships, migrations, integrity, backups,
and data lifecycle.

---

## 10 — API ARCHITECTURE

`10_API_ARCHITECTURE.md`

Defines API architecture, interfaces, contracts,
authentication, versioning, error handling,
validation, and integration rules.

---

## 11 — AI CORE

`11_AI_CORE.md`

Defines the AI architecture, intelligence layers,
reasoning, orchestration, decision support,
automation boundaries, and AI subsystem responsibilities.

---

## 12 — KNOWLEDGE GRAPH

`12_KNOWLEDGE_GRAPH.md`

Defines knowledge representation, relationships,
entities, indexing, retrieval, provenance,
and knowledge lifecycle.

---

## 13 — PLUGIN SYSTEM

`13_PLUGIN_SYSTEM.md`

Defines plugin architecture, registration,
permissions, lifecycle, isolation, compatibility,
and extension rules.

---

## 14 — MICROSERVICES

`14_MICROSERVICES.md`

Defines service boundaries, communication,
ownership, scalability, reliability,
service lifecycle, and dependency rules.

---

## 15 — SECURITY

`15_SECURITY.md`

Defines security architecture, threat model,
authentication, authorization, secrets,
privacy, auditing, isolation, incident handling,
and security verification.

---

## 16 — DEVOPS

`16_DEVOPS.md`

Defines development operations, CI/CD,
automation, environments, builds, releases,
deployment, monitoring, and operational controls.

---

## 17 — UI/UX SYSTEM

`17_UI_UX_SYSTEM.md`

Defines interface architecture, design principles,
accessibility, consistency, navigation,
responsive behavior, and user experience rules.

---

## 18 — TESTING

`18_TESTING.md`

Defines testing strategy, test levels,
coverage expectations, automation,
integration testing, security testing,
performance testing, regression testing,
and release gates.

---

## 19 — PROJECT MEMORY

`19_PROJECT_MEMORY.md`

Defines how important project knowledge,
historical context, lessons, constraints,
and long-term memory are maintained.

---

## 20 — FEATURE REGISTRY

`20_FEATURE_REGISTRY.md`

Authoritative registry of project features.

Each feature should eventually have:

- Feature ID
- Name
- Description
- Priority
- Dependencies
- Status
- Owner/module
- Implementation reference
- Test reference
- Documentation reference
- Completion evidence

---

## 21 — MODULE REGISTRY

`21_MODULE_REGISTRY.md`

Authoritative registry of software modules.

Each module should eventually have:

- Module ID
- Name
- Purpose
- Location
- Dependencies
- Interfaces
- Status
- Tests
- Security requirements
- Documentation
- Version

---

## 22 — API REGISTRY

`22_API_REGISTRY.md`

Authoritative registry of APIs and interfaces.

---

## 23 — DATABASE REGISTRY

`23_DATABASE_REGISTRY.md`

Authoritative registry of database entities,
schemas, migrations, indexes, relationships,
and data ownership.

---

## 24 — AI REGISTRY

`24_AI_REGISTRY.md`

Authoritative registry of AI components,
models, agents, pipelines, prompts,
capabilities, restrictions, and verification.

---

## 25 — DECISION REGISTRY

`25_DECISION_REGISTRY.md`

Authoritative index of important architectural,
engineering, product, security, and operational decisions.

Detailed decisions must also be recorded in:

`docs/DECISIONS/DECISION_LOG.md`

---

## 26 — IDEA VAULT

`26_IDEA_VAULT.md`

Stores future ideas, experimental concepts,
potential improvements, and deferred capabilities
without confusing them with committed requirements.

---

## 27 — CHANGELOG

`27_CHANGELOG.md`

Records meaningful project changes by version/release.

---

## 28 — VERSION HISTORY

`28_VERSION_HISTORY.md`

Records project versions and major milestones.

---

## 29 — RELEASE PROCESS

`29_RELEASE_PROCESS.md`

Defines release preparation, verification,
approval, versioning, tagging, deployment,
rollback, and post-release procedures.

---

## 30 — LONG-TERM ROADMAP

`30_ROADMAP_20_YEARS.md`

Defines the long-term strategic roadmap.

The roadmap is planning guidance and must not be
treated as proof that a feature has been implemented.

---

## 31 — BI-BUGS PEST CONTROL WEBSITE REQUIREMENTS

`31_WEBSITE_REQUIREMENTS.md`

Records confirmed website scope, candidate customer journeys,
unknown business requirements, source-of-truth rules, and the
requirements-capture work needed before website implementation.

Unknown details must remain unknown until confirmed by BI-BUGS.

---

## 32 — WEBSITE DISCOVERY AND OWNER INPUT WORKBOOK

`32_WEBSITE_DISCOVERY_WORKBOOK.md`

Captures owner decisions for website identity, brand assets, approved pest-control services/content, service geography, contact channels, customer enquiry/booking behavior, staff workflow, candidate sitemap, design, and operations. All unconfirmed values remain UNKNOWN; this workbook does not authorize implementation or publication.

---

## 33 — LIFECYCLE STATUS AND BACKWARD-COMPATIBILITY STANDARD

`33_LIFECYCLE_STATUS_STANDARD.md`

Defines canonical lifecycle dimensions, recognized historical header aliases, safe interpretation rules, and the read-only audit command (current numbered specification range 01–37). Legacy labels remain intact until a reviewed migration is approved; `ACTIVE` never implies owner approval or working software.

---

## 34 — CROSS-DOCUMENT SEMANTIC TRACEABILITY AUDIT

`34_CROSS_DOCUMENT_TRACEABILITY_AUDIT.md`

Records verified consistency checks, traceability gaps, scope-control risks, implementation boundaries, and follow-up owner/release gates across website scope, architecture, registries, security, testing, and roadmap. Findings are not owner-approved until reviewed.

---

## 35 — LOCATION CATALOGUE AND COVERAGE GOVERNANCE

`35_LOCATION_CATALOGUE_AND_COVERAGE_GOVERNANCE.md` and `LOCATION_AREA_REGISTER.json`

Defines the India and International selector scopes, owner-selected active districts, imported reference datasets (LGD 36 States/UTs and 770 districts; UN M49 248 country/areas; GeoNames 549,031 populated places), source/attribution boundaries, and separation from per-service availability.

## 36 — OWNER APPROVAL PACKET

`36_OWNER_APPROVAL_PACKET.md`

Consolidates DEC-BBE-001–011 as already-settled decisions, the remaining OI-01–OI-11 owner choices, conservative proposed defaults, release-1 scope freeze, future selector licensing/data gates, and evidence required for Documentation Phase 1 acceptance. This is a decision aid only; proposed defaults are not approvals.

## PROJECT-CONTROL VALIDATORS

- `scripts/validate_decision_registry.py` — canonical decision-log/registry integrity.
- `scripts/validate_website_requirement_traceability.py` — WREQ definitions, OI-01–OI-11 state, owner-approval boundaries and decision references.

- `../scripts/validate_website_source_gate.py` and `../testing/test_validate_website_source_gate.py` — read-only validation of the owner-controlled new-build source decision in Specification 32.
- `../scripts/validate_location_register.py` and `../testing/test_validate_location_register.py` — read-only validation of the owner-area register and coverage safeguards.
- `../scripts/import_location_reference_data.py` — explicit source import/refresh for LGD, UN M49 and GeoNames.
- `../scripts/validate_location_catalogue.py` and `../testing/test_validate_location_catalogue.py` — strict validation of imported location reference datasets. See `data/README.md`.

---

## 99 — PROJECT PROGRESS

`99_PROJECT_PROGRESS.md`

Authoritative live progress dashboard.

It must track:

- Overall progress
- Documentation progress
- Architecture progress
- Implementation progress
- Testing progress
- Security progress
- Deployment progress
- Completed work
- Current work
- Blocked work
- Remaining work
- Current milestone
- Next milestone
- Known gaps
- Verification evidence
- Last update
- Related commit/version

---

# 5. SUPPORTING MASTER DOCUMENTATION

The following directories contain supporting
project-control documentation.

## Decisions

`docs/DECISIONS/`

Contains important project decisions and their rationale.

Primary file:

`DECISION_LOG.md`

---

## Master System — Supporting Entry Points

`docs/MASTER_SYSTEM/`

Contains supporting governance summaries and entry points. These files do not override the canonical numbered specifications.

Primary file:

`MASTER_CONSTITUTION.md` — supporting summary; the canonical normative constitution is `02_ENGINEERING_CONSTITUTION.md`.

---

## Project Memory

`docs/PROJECT_MEMORY/`

Contains persistent project knowledge and feature memory.

Files:

- `PROJECT_MEMORY.md`
- `FEATURE_MEMORY.md`

---

## Roadmap

`docs/ROADMAP/`

Contains executable project planning.

Files:

- `MASTER_ROADMAP.md`
- `PHASES.md`

---

## Rules

`docs/RULES/`

Contains operational development rules.

Files:

- `AI_RULES.md`
- `CODING_RULES.md`
- `ENGINEERING_RULES.md`
- `SECURITY_RULES.md`

---

## Standards

`docs/STANDARDS/`

Contains technical standards.

Files:

- `CODING_STANDARD.md`
- `FOLDER_STANDARD.md`
- `NAMING_STANDARD.md`

---

# 6. IMPLEMENTATION AREAS

The repository implementation is divided into:

```text
ai-core/
backend/
frontend/
mobile/
cloud/
database/
deployment/
hardware/
scripts/
testing/
```



## Documentation completion control

`DOCUMENTATION_COMPLETION_MATRIX.md` tracks semantic-review status, owner-input gates, cross-document acceptance criteria, and the completion checklist for Documentation Phase 1.

## 7. Current repository and documentation control baseline — 2026-11-19

The historical inventory statements above are dated snapshots and must not be read as the current repository state. The current verified source inventory is a limited static website foundation (`frontend/index.html`, `frontend/assets/css/styles.css`, `frontend/assets/js/main.js`, and `frontend/README.md`), documentation validators in `scripts/`, and project-control/frontend-shell tests in `testing/`. The architecture directories `ai-core/`, `backend/`, `cloud/`, `database/`, `deployment/`, `hardware/`, and `mobile/` contain placeholders only at this baseline. No backend/API service, application database, AI runtime, customer/staff business workflow, mobile/hardware capability, or production deployment is verified.

The `DOCUMENTATION_COMPLETION_MATRIX.md` file is an **auxiliary documentation control artifact**, not a numbered Master Specification. The `35` entry in the map above refers to the website source-decision validator script and its tests. Keep these two meanings distinct; the matrix tracks document review and owner-input gates but does not replace this Master Index or approve any requirement.

The current controlling delivery scope remains DEC-BBE-001 and DEC-BBE-002. Specifications 31 and 32 remain the canonical website requirements and owner-input capture documents. The source/new-build route is resolved; service content, brand, sitemap, customer journey, data/privacy, staff workflow, hosting, domain, and production release are not resolved by that decision.

**Index review result:** Authority hierarchy, document map, auxiliary matrix distinction, and current repository evidence are reconciled. Owner acceptance of the Master Index and remaining owner-input documents is pending.


Current decision updates: DEC-BBE-009 records sole-owner enquiry authority and `bibugspest24@gmail.com` as the sole designated enquiry destination; DEC-BBE-010 records the owner preference for long-term enquiry retention without automatic time-based deletion, subject to legal/customer-rights and security safeguards. See `25_DECISION_REGISTRY.md`, `31_WEBSITE_REQUIREMENTS.md`, and `32_WEBSITE_DISCOVERY_WORKBOOK.md`.
**M-115 current acceptance control:** Release-1 measurable acceptance criteria are in Specification 32 Section 30; the owner-review packet is Specification 36 Section 17; the execution plan is Testing Specification 18 Section 89.8. These are proposed gates, not product or production evidence.
**M-116 / M-119 validation reconciliation:** Specification 32 Section 31 now distinguishes DEC-BBE-017 owner-approved Name/mobile/message/problem-choice rules from remaining unapproved limits; Owner Approval Packet Section 18 and Testing Specification 18 Section 89.9 are reconciled. Nothing here approves live processing.

**M-117 Phase 2 exit-gate reconciliation (2026-12-28):** Specification 32 Section 32 now maps OI-01–OI-11 to approved Release-1 boundaries, deferred work and evidence needed for Phase 2 closure. Owner Approval Packet Section 19 and Testing Specification 18 Section 89.10 capture the remaining owner/reviewer gates and regression rules. Phase 2 remains active and is not ready to close; see M-117 in Specification 99.\n

**M-118 / DEC-BBE-016:** Release 1 language scope is owner-approved as bilingual (Hindi and English) for Contact, Address and Previous Work. Final copy/translation, default language and switcher/navigation behavior remain separately gated. See Decision Log and Specification 32 Section 33.

**M-119 / DEC-BBE-017 (2026-12-28):** Owner approved amended enquiry validation and the direction for cascading State/District/Tehsil/Ward selection, optional permission-based map-assisted address fill, selectable pest-problem options, full address including postal PIN 476001, owner-only Admin Panel and previous-customer lookup, and feature-specific security design. See Specification 31 WREQ-CJ-006, WREQ-GEO-002, WREQ-ADM-001 and WREQ-SEC-001; Specification 32 Section 34; Specification 36 Section 21. Provider/data/legal/security/implementation gates remain open; no live processing or production release is authorized.

**M-120 (2026-12-28):** Added proposed bilingual selectable pest-problem taxonomy and the Release 1 customer journey. See Specification 31 WREQ-CJ-006 and Specification 32 Section 35; this is not approval of additional services or live form processing. Final editorial, privacy, provider, data, security and operations gates remain open.


**M-121 architecture proposal (2026-12-28):** Specification 15 Section 91 and Specification 32 Section 36 define location hierarchy governance, privacy-minimized customer-record separation and owner-only Admin Panel security. Testing Specification 18 Section 89.14 defines documentation regression checks. No provider, lawful basis, customer source/schema or live processing is approved.


**M-122 location source audit (2026-12-28):** Specification 35 Section 16 and the generated hierarchy audit establish that the 353,197-row OGD snapshot contains District/Subistrict/Village coverage rows but zero Ward rows. It cannot alone satisfy the complete four-level location selector; a separate authoritative Ward source and validated Tehsil master/crosswalk remain required.


**M-123 validation reconciliation (2026-12-28):** DEC-BBE-017 supersedes conflicting M-116 Name/mobile/problem values. Specification 32 Section 31, Owner Approval Packet Section 25 and Testing Specification 18 Section 89.16 now distinguish owner-approved validation direction from remaining unapproved details; no live enquiry processing is authorized.

**M-124 acceptance-matrix reconciliation (2026-12-28):** Specification 32 Section 30.1A maps M-115 criteria to owner decisions and outstanding evidence. DEC-BBE-017 approval is limited to the amended acceptance direction it explicitly records; residual technical thresholds and all runtime/release evidence remain open.

**M-125 official location source update (2026-12-28):** Dedicated OGD District and Sub-District snapshots (785 / 7,151 rows) are now checksum-pinned and parent-validated across 36 States/UTs. Specification 35 Section 17 and the audit JSON record source freshness and missing-label caveats. Official Ward report/NAPIX access is identified but not yet acquired; the full four-level selector remains blocked.

**M-126 bilingual copy/IA proposal (2026-12-28):** Specification 32 Section 39 reconciles English/Hindi copy for the then-approved three public areas and proposes a simple one-page layout; DEC-BBE-019 later adds Services. DEC-BBE-016 language scope is already approved; exact wording, layout and switcher/default behavior remain for review.

**M-127 database architecture proposal (2026-12-28):** Specification 09 Section 89 and Database Registry Section 20 define proposed owner-only Customer/Enquiry logical entities DATA-0001–DATA-0012. No physical database/schema/migration exists; privacy, source, provider, key management and lifecycle gates remain open.

**M-128 enquiry delivery proposal (2026-12-28):** Security Specification 15 Section 92 defines a proposed delivery state machine, idempotency/retry safety, outage recovery and provider/mailbox gates. No provider or live processing is approved.


## 37 — PHASE 2 GATE REGISTER

`37_PHASE2_GATE_REGISTER.md`

Consolidates current Phase 2 owner/provider/qualified-review and runtime evidence gates, their canonical requirement/decision links, closure evidence, deferrability, safe defaults and release impact. It does not replace the Decision Log or approve processing, providers or production.

## 38 — RELEASE 1 UI/UX INTERACTION BLUEPRINT

`38_RELEASE1_UI_UX_BLUEPRINT.md`

Defines a reviewable four-experience public-site interaction blueprint including Services, bilingual form/page states, the owner-only Admin conceptual screens, responsive/accessibility criteria and explicit owner-review choices. Proposals remain unapproved until the owner decides; no live processing or release authority is granted.


## M-130 — Phase 2 completion baseline

Specification 31 Sections 43–44 define the deterministic enquiry validation contract and the complete requirements-discovery exit boundary. Specification 37 Section 7 separates Phase 2 requirements closure from downstream privacy/legal, provider, security implementation and production gates. Formal Phase 2 closure still requires the owner's explicit acceptance of the complete requirements baseline.

## M-131 — Phase 2 formally accepted and closed

DEC-BBE-018 records owner acceptance of the M-130 Phase 2 requirements baseline. Phase 2 Requirements & Business Discovery is CLOSED at 100%. Phase 3 UI/UX and Product Design is now the active phase; exact final copy, visual system, navigation/language behavior and interaction/accessibility evidence remain design gates. Acceptance does not authorize live data processing, provider selection, purchases, hosting/DNS changes or production release.


**M-135 owner clarification (2026-12-29):** DEC-BBE-019 supersedes the previous all-website-work pause interpretation. Website coding remains deferred until documentation is complete; Phase 3 design/documentation continues. Public scope includes Services, Contact, Address and Previous Work. WREQ-SRV-001 records Services scope; per-service public claims remain individually gated.


**M-136 — Service publication matrix and detailed four-experience design:** `data/SERVICE_PUBLICATION_APPROVAL_MATRIX.csv` contains one review row for each of the 113 candidate services; all remain blocked pending owner capability/evidence, safety/compliance, coverage, limitations and bilingual-content approval. Specification 38 Sections 11–14 define the detailed Services, Contact, Address and Previous Work templates, shared navigation, visual/3D fallbacks, mobile behavior and proposed performance/accessibility evidence.

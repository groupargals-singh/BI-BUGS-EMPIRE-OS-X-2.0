# Master Roadmap

**Status:** Draft planning view; dates and delivery commitments are not established.

Canonical strategy: `../MASTER_SPECIFICATION/30_ROADMAP_20_YEARS.md`.


Documentation control: use `../MASTER_SPECIFICATION/DOCUMENTATION_COMPLETION_MATRIX.md` as the document-by-document acceptance checklist. The matrix is a control artifact, not a percentage increase or owner approval.

## Ordered work themes
1. **ACTIVE — Documentation and owner-acceptance gate.** The document-by-document semantic review of Specifications 00–36 and supporting documents is recorded complete. The internal package is ready for owner review; OI-00 is resolved; OI-01–OI-07 are partially resolved within their narrow recorded boundaries; OI-08–OI-11 remain open. DEC-BBE-011 / WREQ-WEB-001 limit release 1 to Contact (including enquiry-form presence), supplied Address and evidence-backed Previous Work / Work Record. M-101 consolidates the remaining owner decisions and acceptance evidence; M-102 and M-103 reconcile current cross-document gates and superseded retention wording. Remaining work includes explicit owner dispositions, future-scope source/licensing and crosswalk gates, final verification and package acceptance. No new product-coding work starts before the documentation gate is accepted. See `../MASTER_SPECIFICATION/DOCUMENTATION_COMPLETION_MATRIX.md`, `../MASTER_SPECIFICATION/34_CROSS_DOCUMENT_TRACEABILITY_AUDIT.md` and `../MASTER_SPECIFICATION/36_OWNER_APPROVAL_PACKET.md`.
2. **NEXT AFTER DOCUMENTATION ACCEPTANCE — Requirements:** convert only explicitly approved remaining owner inputs into traceable `WREQ-*` requirements; do not infer service capability, public claims, form fields or workflows.
3. **NEXT — UI/UX:** define exact copy, approved brand assets, language, responsive behavior and accessibility acceptance criteria for the three approved release-1 areas.
4. **EXISTING FOUNDATION ONLY:** the responsive static website shell is a limited prototype; its presence does not implement the approved Contact journey. Enquiry-form presence is approved, but fields, privacy notice, validation, secure delivery and processing remain unapproved and unimplemented.
5. **AFTER REQUIREMENTS:** establish unit, integration, security, contract and acceptance tests against approved workflows.
6. **AFTER DESIGN / SECURITY / DATA APPROVAL:** implement only the approved Contact, supplied Address and evidence-backed Previous Work scope; do not add excluded pages or unapproved features.
7. **BEFORE PRODUCTION:** verify hosting, HTTPS, backup/restore, monitoring, incident response, release approval and rollback with named owner evidence.
8. **COMPLETED — Lifecycle metadata standard and migration.** Specifications 01–36 declare lifecycle dimensions using canonical labels or documented legacy aliases. The read-only audit utility is `scripts/validate_spec_lifecycle.py`; preserve legacy meaning and never infer owner approval from `ACTIVE` labels. Semantic document review is recorded; owner acceptance remains separate.

9. **RESOLVED — Website source and first-release journey scope.** The owner confirmed a new official BI-BUGS website from scratch (DEC-BBE-002). DEC-BBE-011 / WREQ-WEB-001 now approve the first-release Contact, supplied Address and evidence-backed Previous Work journey. Exact public content, portfolio evidence/permissions, form schema/privacy processing, design, hosting and release acceptance remain gated; do not treat the scope decision as implementation approval.

**Documentation re-audit — 2026-11-17:** Master Index lifecycle metadata, Testing Architecture controls, new-build decision wording, cross-document audit status, and the current progress snapshot were corrected. Automated structural checks pass; semantic owner review and remaining owner inputs are still open.

Each theme needs an owner, acceptance criteria, dependency list, and test evidence before being marked done.

**Current priority reconciliation — 2026-11-18:** Documentation Phase 1 is the active workstream. Historical source-gate and zero-source inventory statements remain dated history; current status is DEC-BBE-002 resolved and a static frontend shell present. No further product coding is authorized by this roadmap until the documentation gate is accepted.

**Security architecture review — 2026-11-18:** Specification 15 now maps reusable security controls to the current static website and marks forms, accounts, booking, payments, backend/API/database, AI/plugins, mobile, and hardware as conditional/not approved/not implemented. The data/privacy approval gate and minimum public-release security evidence are defined in Specification 15 Section 89. Owner acceptance and implementation evidence remain outstanding; documentation review continues before product coding.

**DevOps/release review — 2026-11-18:** Specifications 16 and 29 now distinguish the present static website baseline from conditional infrastructure and future workflows, separate documentation commits from software releases, and define evidence required for the first public website release, recovery, and operational ownership. Hosting, domain, CI provider, deployment, and production remain unapproved/unimplemented.


**AI/data extensibility scope review — 2026-11-18:** Specifications 11–14 and 19 now explicitly distinguish BI-BUGS product requirements from reusable AI, knowledge-graph, plugin, and microservices patterns. AI, graph storage, plugins, and microservices remain unapproved for the first website release; project memory is not a customer/employee data store. Adoption requires a specific business requirement, security/data controls, registry traceability, tests, and owner approval. Documentation Phase 1 remains active.

## Current execution snapshot — 2026-12-27 (reconciled)

Documentation Phase 1 remains active; the latest reconciled estimate is 81% provisional (M-101; updated completion matrix rubric). The specification-by-specification and supporting-document semantic reviews are recorded as complete through Specification 36; the consolidated owner decision/evidence checklist is `36_OWNER_APPROVAL_PACKET.md`, and the current audit gates were reconciled in M-102. Remaining authoritative source exception dispositions, resource-specific redistribution terms for future selector use, per-service coverage, owner-input, final verification, and acceptance gates are listed in the Documentation Completion Matrix. The source decision is resolved, but business content and first-release workflow are not. Keep phase percentages provisional and do not mark the phase complete until the matrix's acceptance checklist and owner approval are satisfied.


**Consistency reconciliation — 2026-11-20:** The internal documentation package is ready for owner review, not owner-accepted. OI-01–OI-11 remained open at this historical milestone. Approved decisions alone may become `WREQ-*` records; no speculative registry population is allowed. Milestone 67 updates the canonical audit and revision history.

**Owner-input reconciliation — 2026-11-21:** OI-01 is partially resolved for the legal/business identity fact only: `BI-BUGS Pest Control Services Pvt Ltd` is recorded in WREQ-C-001. Public display wording and brand assets remain owner approval items. OI-02 is partially resolved for catalogue breadth: owner directed a comprehensive 71-entry candidate taxonomy in Specification 32 Section 4. Individual BI-BUGS service availability, delivery capability, partner/referral status, exclusions, coverage, permissions, treatment details and claims remain unverified. OI-03–OI-11 remain open. Documentation remains 70% provisional.


**Comprehensive service catalogue — 2026-11-21:** Owner requested inclusion of the full range of pest-control services. Specification 32 now contains 71 grouped candidate entries, with allied cleaning/hygiene/weed services explicitly separated from core pest control. Only individually verified and owner-approved services may be published as available. Milestone 70 records the catalogue capture; documentation progress remains 70% because service capability/claims and other owner acceptance gates are still open.


**Service approval control gate — 2026-11-23:** All 71 WDS candidate entries now carry explicit provider/delivery, evidence, coverage, compliance/safety, owner approval, content approval, and publication status fields. They default to blocked. The strict service-catalogue validator and unit tests prevent publication unless all required gates are satisfied. This completes the internal approval-control design, not the owner verification of the services themselves.


**Geographic selector scope — 2026-11-23:** Owner approved a distinct India selector covering all States/UTs and cities, plus a separate `International / World` country selector (DEC-BBE-003 / WREQ-GEO-001). This is a location-selection requirement only; it does not imply BI-BUGS has active service coverage across India or internationally. Actual coverage and contact details remain open under OI-03. Documentation Phase 1 remains 70% provisional.


**Initial owner-declared areas/contact — 2026-11-23:** Owner supplied Chambal region, Gwalior, Bhopal, Indore, Jaipur, Jaisalmer and Agra as initial active-area declarations; Other India and international selector entries remain inactive until later activation. The owner subsequently selected all districts in MP divisions Chambal, Gwalior, Bhopal and Indore (21 districts total) and added Rajasthan Dholpur; prior Jaipur, Jaisalmer and Agra selections remain. Head-office address text is now captured as Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001; map pin/coordinates remain pending. Public phones/email are captured. Service-specific availability remains subject to the per-service publication gate. Documentation Phase 1 remains 70% provisional.


**Division/district selection update — 2026-11-23:** Owner selected all 21 districts under MP divisions Chambal, Gwalior, Bhopal and Indore, plus Rajasthan Dholpur. See DEC-BBE-005 and Specification 31 Section 23. This is a location-selector/owner-area selection, not blanket confirmation of all service coverage. Documentation Phase 1 remains 70% provisional.


**Head-office address update — 2026-11-23:** Owner supplied “Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001”. Recorded in DEC-BBE-006 and Specification 31 Section 24. No map pin/coordinates inferred; business hours and emergency policy remain open. Documentation Phase 1 remains 70% provisional.


**Location reference-data import — 2026-11-23:** Imported and validated the official LGD State/UT and district hierarchy (36 States/UTs; 770 districts), UN M49 country/area catalogue (248 total; 247 International), and GeoNames populated-place search index (549,031 records; 548,995 State/UT crosswalks; 429,615 district crosswalks). Source/attribution boundaries are documented. GeoNames includes villages/localities and is not an official city-only municipal list; LGD ULB/city cross-check, selector scope and selected areas are owner-approved and per-service coverage remain open. Documentation remains 70% provisional; no frontend selector is implemented.


**Owner-review consolidation — 2026-11-23 (M-078):** Specification 32 Section 17 now contains one conservative first-release proposal covering OI-01–OI-11, so the owner can review a coherent baseline instead of receiving repeated fragmented questions. All proposed choices remain unapproved until explicitly accepted or edited. Specification 35 Section 9 records discovery of the official OGD/LGD Local Bodies resource; a verified ULB export/import and cross-check remain open. Documentation remains 70% provisional; no product coding begins before owner acceptance.

**Location crosswalk gap audit — 2026-12-25 (M-079):** Added a reproducible, non-authoritative inventory of 119,416 GeoNames records lacking an LGD district crosswalk, grouped into 265 GeoNames admin2 combinations. The report deliberately assigns no district IDs. The remaining official LGD ULB/city cross-check, source-backed mapping review where required, owner decisions and explicit documentation acceptance remain open. Documentation remains 70% provisional; no product coding begins before acceptance.


**LGD ULB import and district crosswalk — 2026-12-25 (M-080):** Imported the pinned 2026-12-08 LGD ULB master/coverage source archives (third-party archive, not direct OGD download), and refreshed current State/UT/district hierarchy directly from LGD on 2026-12-25. The data contains 5,050 ULBs, 35,416 coverage rows and 5,136 unique ULB/district pairs. Twelve district codes/92 coverage rows are not present in current official LGD; 29 current official districts have no coverage row; 60 coverage-only and 12 master-only ULB codes remain enumerated. No district ID is inferred and no service coverage is claimed. Documentation remains 70% provisional; direct official ULB acquisition, exception resolution, GeoNames reconciliation and owner acceptance remain open.


**Current-state reconciliation — 2026-12-26 (M-081):** Corrected live owner-input summaries to OI-00 resolved; OI-01–OI-03 partially resolved; OI-04–OI-11 open. The India/International selector and 25 selected districts are approved as selector inputs, not as per-service coverage. Remaining location work is official ULB acquisition/source terms, unresolved district/ULB exceptions, GeoNames district reconciliation and service-specific coverage evidence. Documentation Phase 1 is 71% provisional after the cross-document status reconciliation; owner acceptance remains pending.


**GeoNames/LGD candidate audit — 2026-12-26 (M-082):** Added a strict exact normalized State/UT + district-name candidate report for the 265 unmatched GeoNames admin2 groups: 48 unique candidates, 217 with no exact candidate, zero ambiguous. No IDs were assigned; all 119,416 source place records remain unresolved until independent authoritative review. Documentation remains 71% provisional.


**Official OGD LGD API — 2026-12-26 (M-083):** Verified resource UUID, 15 fields, 353,197 mixed records, 2026-12-25 update timestamp and first 10,000 records. Full paginated export is pending a registered data.gov.in API key because page-embedded key requests time out/return 502. A safe importer and five tests are added. Documentation remains 71% provisional.

**Official OGD LGD full import and urban ULB derivation — 2026-12-26 (M-084):** Completed all 353,197 official OGD records over 36 pages and generated 5,048 unique urban local-body codes with 11,083 coverage rows. Seventy-four type-conflict codes and 29 name-conflict codes are retained for review. Snapshot comparison with the 2026-12-08 archive enumerates 72 archive-only and 70 OGD-only codes plus 31 name differences. No district or service coverage is inferred. Documentation remains 71% provisional pending owner inputs, review and package acceptance.

**District reconciliation / GeoNames fuzzy triage — 2026-12-26 (M-085):** Compared 679 OGD District entity codes with current LGD: 662 exist (643 normalized name/State matches, 19 same-code variants), 17 absent, 8 multi-descriptor. Added fuzzy triage across 265 unmatched GeoNames admin2 groups (48 exact, 31 high-similarity, 41 possible, 145 weak/no match). All candidate matches remain unassigned pending authoritative review. Documentation remains 71% provisional.

**First-release enquiry form decision — 2026-12-26 (DEC-BBE-007):** Owner approved a website enquiry form alongside phone/email contact. `WREQ-CJ-002` recorded. Exact fields, privacy/consent, retention, secure destination, staff handling and tests remain open; no personal data may be collected until approved. OI-04 is partially resolved; documentation remains 71% provisional.

## First-release product brief — 2026-12-26

A coherent first-release proposal is recorded in Specification 32 Section 19 and traced into Specifications 31, 15 and 17. It proposes an informational website plus the owner-approved enquiry-form presence, phone and email. Proposed form schema, privacy/data lifecycle, staff workflow, sitemap, visual direction, accessibility target and exclusions are documented for owner review. These remain proposals except for the presence of the form under DEC-BBE-007. Do not begin live customer-data collection or production deployment until owner/privacy/operations/security gates are approved and tested.


## Location reference milestone M-088 — 2026-12-26

A 577-row evidence-based exception register now consolidates all currently identified OGD ULB type/name conflicts, snapshot differences, OGD district-code variants and GeoNames admin2 groups. This completes the review-inventory tooling for the current imported sources, not the authoritative resolution of each record. No candidate crosswalk or BI-BUGS service area is activated. The official OGD acquisition manifests now correctly state that the complete 353,197-row import succeeded. Documentation is 76% provisional; coding remains gated on documentation acceptance.


## Decision governance milestone M-091 — 2026-12-26

All seven current owner decisions are now schema-checked and cross-checked against the Decision Registry. The validator is read-only and does not create or approve decisions. Registry service implementation and owner acceptance of the registry schema remain future gates.


## Requirement traceability control — M-092 (2026-12-26)

The WREQ/OI/decision-reference validator and focused tests pass. It verifies the current requirement inventory and preserves the boundary between owner-approved form presence and proposed form fields/data processing. Seven owner-input groups and explicit documentation-package acceptance remain open; the documentation phase was 77% provisional at M-092.


M-094 strengthened the website requirements validator so DEC-BBE-007 cannot be interpreted as approval of personal-data fields or processing. Nine focused tests passed at M-094; OI-05–OI-11 remained open and Documentation Phase 1 was 77% provisional at that milestone.


**Expanded service catalogue — 2026-12-27 (M-095):** Preserved the original 71 candidate services and added 42 spray/application and pipeline/infrastructure candidates, bringing the controlled catalogue to 113 entries. The additions include drainage/sewer/stormwater pipelines, utility ducts, cable conduits, HVAC/service voids, pipe racks, manholes, pump/valve chambers, pipeline-corridor rodent proofing, source reduction and integrated pipeline-corridor pest management. The catalogue validator now checks 113 sequential IDs. All entries remain blocked pending individual BI-BUGS capability/evidence/coverage/compliance/owner/content approval; catalogue breadth is not a service-availability claim.


**Fertilizer / khad-bhandar exclusion — 2026-12-27 (M-096 / DEC-BBE-008):** Owner instructed removal of all fertilizer/khad-bhandar pest-control work while retaining other service candidates. Fertilizer shops/stores, fertilizer godowns and fertilizer-stock treatment/inspection/fumigation are explicitly excluded. Generic warehouse/commodity wording was tightened; unrelated warehouse, grain and eligible food-storage services remain. Eight decisions and the 113-entry catalogue are validated. OI-02 capability/evidence/coverage/publication approvals remain open. Documentation Phase 1 is 78% provisional; owner review/acceptance is still required.


**Full verification refresh — 2026-12-27 (M-097):** Re-ran the full 74-test suite and the decision, website requirement, lifecycle, source, 113-service, 25-district, location-catalogue and ULB validators; regenerated the official OGD urban reference, district audit, GeoNames exact/fuzzy inventories and 577-row exception register. All passed, with unresolved source records retained and no inferred assignments. Corrected F-05 wording to reflect that DEC-BBE-002 already resolved the new-build route; approved requirements and actual product evidence remain pending. Documentation stays 78% provisional because owner decisions and explicit package acceptance are still open.


### M-098 — Sole-owner enquiry authority and destination (2026-12-27)

- Recorded DEC-BBE-009: the project owner is the sole owner/founder and only authorized enquiry handler; `bibugspest24@gmail.com` is the sole designated enquiry destination.
- Updated OI-06 to PARTIALLY RESOLVED; no other staff access or alternate recipient is authorized.
- Kept OI-05 privacy, secure delivery, retention/deletion, abuse protection and release verification gates open.
- Updated the canonical decision registry and website requirements/workbook; strengthened traceability validation and its regression fixture for the new partial-resolution state.
- Verification: decision registry 9/9 PASS; website requirement traceability PASS (11 groups, 6 fully open); focused tests 9/9 PASS; full suite 74/74 PASS; `git diff --check` PASS.


## M-100 — Release-1 sitemap and requirement reconciliation — 2026-12-27

The owner-approved release-1 scope is Contact (including enquiry-form presence), supplied Address and evidence-backed Previous Work / Work Record only. WREQ-WEB-001 is linked to DEC-BBE-011. The older seven-page proposal and 90-day retention proposal are superseded; the India/International selector remains approved future scope but is deferred from release 1. The internal Markdown link/fence validator was added and passed. Full suite PASS (81/81), Markdown integrity PASS (65 files / 10 local links), decision registry 11/11, requirement traceability PASS, lifecycle 35/35, source/service/location/ULB validators PASS. Documentation remains 81% provisional pending remaining owner inputs, source/licensing dispositions and explicit package acceptance. No new product coding is authorized before the documentation package is accepted.


**Phase transition — 2026-12-27 (M-106):** Documentation Phase 1 is formally closed under DEC-BBE-013. Phase 2 Requirements & Business Discovery is active. Owner-approved form field inventory and high-level responsive design direction are captured as DEC-BBE-014, WREQ-CJ-004 and WREQ-UX-001. Requiredness beyond optional Email and live personal-data processing remain unresolved/gated.

**M-107 update — 2026-12-27:** Converted accepted Release-1 defaults into WREQ-ID-001, WREQ-CNT-001, WREQ-ADDR-001 and WREQ-WORK-001. Added a content/evidence acceptance matrix and validator regression coverage. This improves requirement traceability only; product implementation and release gates remain unchanged.

**M-108 update — 2026-12-27:** Prepared a proposed enquiry privacy/data-flow design with three architecture options, a low-footprint option for owner review, and explicit legal/provider/security blockers. WREQ-DATA-001 remains PROPOSED; no personal-data processing is authorized.

**M-109 update — 2026-12-27:** Added WREQ-CJ-005 with suggested requiredness and validation behavior for the six enquiry fields. Email remains optional; the other five remain unapproved until the owner explicitly decides.

**M-110 update — 2026-12-27:** Added WREQ-UX-002 with a proposed low-fidelity hierarchy for the three approved areas. Separate pages vs one page with anchors and launch languages remain undecided; no new page or feature is approved.


**M-111 update — 2026-12-27:** DEC-BBE-015 records the owner's approval of enquiry field requiredness. Name, Mobile number and Pest-control problem are required; Email, City/District and Message are optional. Detailed validation and all privacy/security processing gates remain open; no live data processing or form implementation is authorized.


**M-112 update — 2026-12-27:** Documented the enquiry threat model, trust boundaries, STRIDE threats, required mitigations and release-blocking evidence. Added a synthetic-data security test plan. This does not authorize live customer-data processing or production release.


**M-113 update — 2026-12-27:** Documented a proposed manual owner-only enquiry lifecycle, operational boundaries and future synthetic test plan. No operational workflow or live processing is authorized.


**M-114 update — 2026-12-27:** Added restrained English and Hindi copy drafts for the three approved Release-1 areas. Neither language is selected or approved; publication remains blocked pending owner copy approval.
**M-115 update — 2026-12-28:** Added a measurable Release-1 acceptance checklist and evidence-based test matrix. Owner approval and implementation/runtime evidence remain pending; no live enquiry processing or production release is authorized.
**M-116 update — 2026-12-28:** Added a decision-ready enquiry validation/privacy/security proposal and future synthetic test plan. Owner/legal/provider decisions and all live processing gates remain open.

**M-117 — Phase 2 exit-gate reconciliation (2026-12-28):** All OI-01–OI-11 are mapped to their Release-1 disposition, downstream gates and closure evidence. Phase 2 remains active/not ready for closure pending owner language/copy/layout selection, validation approval, qualified privacy/legal review, secure provider/data-region decision, mailbox/end-to-end evidence, acceptance-matrix approval and hosting/operations decisions. No live data processing or product coding is authorized by this reconciliation.\n

**M-119 update — 2026-12-28:** Owner-approved DEC-BBE-017 expands Release 1 requirements to include an owner-only protected Admin Panel and previous-customer lookup, cascading State/District/Tehsil/Ward selection, optional permission-based location-assisted address fill, selectable problem choices and feature-specific security design. The public Contact/Address/Previous Work areas and bilingual scope remain. Provider, data, privacy, architecture and runtime evidence gates remain mandatory.

**M-120 update — 2026-12-28:** Documented proposed bilingual problem choices and customer journey, keeping problem categories separate from service claims and preserving owner-only Admin Panel, optional permission-based location assistance and manual fallback.


**M-121 update — 2026-12-28:** Added detailed location catalogue, customer-record separation and owner-only Admin security architecture proposals with STRIDE-aligned synthetic test requirements. Provider, data, privacy/legal and runtime gates remain open; no live processing is authorized.


**M-122 update — 2026-12-28:** Completed reproducible official OGD hierarchy-level audit and regression tests. The source contains zero Ward rows; full four-level selector remains blocked pending separate authoritative Ward source and validated Tehsil hierarchy.


**M-123 update — 2026-12-28:** Active enquiry validation and synthetic test documentation now follows DEC-BBE-017; stale M-116 values are explicitly superseded. No live enquiry processing is authorized.

**M-124 update — 2026-12-28:** Acceptance criteria now distinguish owner-approved requirements from residual technical thresholds and future runtime evidence. No production release is implied.

**M-125 update — 2026-12-28:** Added checksum-pinned District/Tehsil reference data and parent validation. The Ward report/API acquisition gate remains open; no complete four-level selector is claimed.

**M-126 update — 2026-12-28:** Added bilingual Release-1 copy and responsive three-section IA proposal; no extra pages or unsupported claims. Final copy/layout approval remains open.

**M-127 update — 2026-12-28:** Documented proposed Customer/Enquiry data separation, owner-only lookup and privacy gates. No database implementation or live customer data is claimed.

**M-128 update — 2026-12-28:** Enquiry delivery and recovery design is documented; provider selection and real-data processing remain blocked pending privacy/security and owner approval.


**M-129 — Phase 2 gate consolidation (2026-12-28):** Specification 37 centralizes 15 open gates and identifies their closure evidence, decision authority, safe deferrals and release impacts. This is a documentation-control improvement; Phase 2 remains active and not ready for exit. No live personal-data processing, provider selection or production deployment is authorized.


**M-130 — Phase 2 requirements baseline (2026-12-28):** Specification 31 Sections 43–44 now provide deterministic enquiry validation requirements, 20 synthetic boundary cases and the phase-exit evidence map. Specification 37 Section 7 distinguishes Phase 2 discovery from later provider/legal/runtime/production gates. Phase 2 is ready for final owner acceptance; formal closure requires that acceptance. No live processing or production approval is inferred.

## Current execution snapshot — 2026-12-28 (M-131)

**COMPLETED — Phase 2 Requirements & Business Discovery (100%, CLOSED).** DEC-BBE-018 records explicit owner acceptance of the complete M-130 baseline. The next active workstream is **Phase 3 — UI/UX & Product Design**. Its work is limited to detailed bilingual copy, approved visual system/assets, layout/navigation/language controls, responsive interactions and accessibility acceptance evidence. No live personal-data processing, provider selection, procurement, hosting/DNS change or production release is authorized. Phase 1 remains closed; Phase 2 is closed; later phases retain their evidence-based status.

**Current execution snapshot — 2026-12-28 (M-132):** Phase 1 Documentation and Phase 2 Requirements & Business Discovery remain formally closed. Phase 3 UI/UX & Product Design is active; Specification 38 records the detailed Release-1 interaction blueprint as a proposal for owner review. Remaining owner choices and downstream privacy/security/data/provider/hosting/release gates remain explicit. No live processing or production release is authorized.


**Current execution snapshot — 2026-12-28 (M-133):** The first responsive static Release-1 frontend prototype is implemented. It contains Contact/enquiry, Business Address, and Previous Work, bilingual Hindi/English switching, and mobile navigation. The enquiry form is preview-only; live submission, Admin authentication, backend/database, authoritative Ward selector, and production deployment remain unimplemented and gated.


## Owner execution direction — 2026-12-28

Website/frontend work is paused at the owner's direction until explicitly restarted. Preserve the current prototype; do not spend further milestones on website polish, browser review or Admin UI. Continue non-website work. M-134 refreshed the 265-group GeoNames district candidate review against the dedicated 785-district OGD snapshot; all mappings remain review-only. Next: M-135 location-data integrity/reconciliation work that can be completed from pinned evidence, then non-website engineering foundations using synthetic data only. Ward source access, public redistribution rights, privacy/legal review, provider selection and production use remain separate gates.

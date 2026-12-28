# BI-BUGS EMPIRE OS-X 2.0 — PHASE 2 GATE REGISTER

**Document ID:** BBEOSX-MS-37  
**Milestone:** M-129 — Phase 2 gate consolidation and readiness evidence  
**Gate register state:** CONTROLLED — no new owner, legal or provider approval is inferred  
**Last reconciled:** 2026-12-28
**Specification status:** PHASE 2 BASELINE READY FOR FINAL OWNER ACCEPTANCE — DOWNSTREAM GATES REMAIN OPEN
**Implementation status:** NOT APPLICABLE — DOCUMENTATION / PROJECT-CONTROL ARTIFACT
**Testing status:** M-129 REGRESSION AND LIFECYCLE AUDIT — SEE PROJECT PROGRESS
**Production status:** NOT APPLICABLE — NOT A PRODUCT RELEASE ARTIFACT

## 1. Purpose and decision rule

This register is the single operational index of unresolved Phase 2 gates. It consolidates existing decisions and evidence; it does not replace the canonical Decision Log, owner approvals, qualified legal/privacy review, provider contracts or runtime evidence. An item is closed only when its named evidence exists and the authorized decision-maker has acted where required.

**Already settled — do not ask again:** DEC-BBE-009 sole owner enquiry handler and sole destination; DEC-BBE-010 long-term retention preference subject to safeguards; DEC-BBE-011 three public areas; DEC-BBE-012 conservative Release-1 defaults; DEC-BBE-013 Documentation Phase 1 acceptance/closure; DEC-BBE-014 six enquiry fields and responsive design direction; DEC-BBE-015 field requiredness; DEC-BBE-016 Hindi and English; DEC-BBE-017 amended problem selection, location, Admin Panel, previous-customer lookup and security direction. Earlier conflicting proposals remain historical/superseded.

## 2. Consolidated gate matrix

| ID | Gate and canonical control | Evidence / closure condition | Authority or dependency | Deferrable? | Safe current default | Release impact |
|---|---|---|---|---|---|---|
| G-01 | Final bilingual public copy and layout — DEC-BBE-011/-016; WREQ-WEB-001/WREQ-UX-003 | Owner editorial acceptance of exact Hindi/English copy, three-area navigation/layout and language-control behavior; factual parity check | Owner | No for public release | Keep draft unpublished; no invented brand asset | Blocks public content freeze |
| G-02 | Previous Work evidence — WREQ-WORK-001 | Each proposed item has genuine job evidence, accuracy check and publication permission | Owner; customer/third-party permission where applicable | Yes, by withholding the section's entries | Empty/withheld state | Does not block release if empty |
| G-03 | Problem taxonomy and “Other” behavior — WREQ-CJ-006; DEC-BBE-017 | Owner editorial acceptance of bilingual selectable labels, single/multiple choice behavior and any optional detail field; no service-availability inference | Owner | No for final form design | Use draft taxonomy only for review; do not publish as final | Blocks form design freeze |
| G-04 | Remaining validation and request limits — WREQ-CJ-005/-006 | Specification of mobile normalization, edge cases, bilingual errors, optional-field bounds, request-size/rate limits, abuse controls; synthetic boundary tests | Engineering/security review; owner for material UX choices | No for operational form | Reject safely; do not activate form | Blocks form activation |
| G-05 | Privacy purpose, lawful basis, notice and rights — WREQ-DATA-001; DEC-BBE-010 | Data inventory/flow, purpose and lawful-basis assessment, approved bilingual notice/consent where required, rights/contact/incident process and qualified review | Owner plus qualified privacy/legal reviewer | No for any personal-data processing | No live collection, storage or transmission | Hard block |
| G-06 | Delivery provider, processor and data region — WREQ-DATA-001; M-128 | Provider identity, terms/DPA as applicable, subprocessor list, data location/transfer assessment, API/idempotency/bounce semantics, security evidence and owner selection | Owner/provider; privacy/security review | Yes, by keeping form non-operational | No provider selected; phone/email displayed only | Hard block |
| G-07 | Company mailbox and sender-domain security — M-128 / Security §92 | Owner-verified MFA/recovery/forwarding settings; sender-domain SPF/DKIM/DMARC evidence where applicable; provider acceptance/receipt distinction tested | Owner/mailbox administrator/provider | Yes, by no email submission | No DNS/mailbox changes; no delivery claim | Hard block |
| G-08 | Location hierarchy source and licensing — WREQ-GEO-002; M-122/M-125 | Authorized publisher Ward access or approved export; direct API contract; verified Tehsil/Ward parent coverage, freshness, language labels, licence/redistribution and reproducible validation | Authorized data publisher/provider; owner for public activation | Yes, if location selector is withheld and manual address remains | Manual locality/address entry; no geolocation | Blocks selector, not basic contact/address release |
| G-09 | Map/geocoding provider and data region — WREQ-GEO-002 | Provider terms, permission UX, data flow, region/transfer, accuracy/retention, billing and failure behavior reviewed; owner selects provider | Owner/provider/privacy review | Yes, by omitting map assistance | Manual entry only; permission not requested | Blocks map-assisted fill only |
| G-10 | Customer source, schema and lawful basis — WREQ-ADM-001; DATA-0001–0012 proposal | Identify legitimate source and record-creation rules, field inventory, purpose/rights/retention; validate Enquiry/Customer separation and search leakage | Owner plus qualified privacy/legal/security review | Yes, by withholding customer history lookup | No import or live customer records; no physical schema | Blocks Admin customer-history capability |
| G-11 | Admin authentication, recovery and security — WREQ-ADM-001/WREQ-SEC-001 | Approved owner-account provisioning, MFA/recovery, session/cookie/CSRF/rate-limit/authorization design, secrets/key management and synthetic security evidence | Owner for recovery/MFA choices; engineering/security review | No for Admin activation | No credentials or live Admin access; deny by default | Hard block for Admin |
| G-12 | Hosting, domain, budget and data location — WREQ-OPS / release controls | Options/costs, provider terms, region, backups, monitoring, TLS, DNS plan and owner purchase/change approval | Owner/provider | Yes during requirements drafting; no for deployment | No purchase, DNS change or deployment | Blocks hosting/deployment |
| G-13 | Operations, support, recovery and incident ownership — WREQ-OPS / DEC-BBE-012 | Named owner-run procedures, backup/restore evidence, RPO/RTO, monitoring, incident/contact route, rollback and maintenance plan | Owner; provider dependencies | No for production release | No production launch | Hard block |
| G-14 | Residual acceptance thresholds and release evidence — M-115/M-124; WREQ-SEC-001 | Browser/device and performance thresholds, accessibility evidence, end-to-end synthetic tests, security/privacy evidence, acceptance matrix sign-off | Owner and qualified reviewers as applicable | No for release; some thresholds may be set during design | Treat unmeasured claims as unverified | Hard block |
| G-15 | Owner processing and production authorization — DEC-BBE-007/-009/-013 | Explicit dated approval for live processing after G-05–G-07/G-11 evidence; separate production release approval after all launch gates | Owner | No | Documentation/design only; no real data or production | Absolute hard block |

## 3. Work that can be completed without new approval

The following are assistant/engineering-controlled documentation tasks and must not be confused with owner or provider decisions:

1. Keep the canonical decision history and supersession links accurate.
2. Maintain the gate register and map each gate to a WREQ, decision, evidence and release impact.
3. Validate all existing owner-approved requirements without re-asking them.
4. Specify synthetic-only tests and fail-closed behavior.
5. Reconcile stale summaries and progress snapshots to current milestones.
6. Keep optional/future features explicitly deferrable where the accepted Release-1 scope permits.
7. Preserve source exceptions, missing Ward data and licensing unknowns without guessing.
8. Keep the form non-operational and avoid live personal-data processing until all hard gates pass.

## 4. Phase 2 exit criteria — superseded by M-130 Section 7

The original M-129 criteria incorrectly mixed discovery completion with later provider/legal/runtime release readiness. Preserve this historical finding, but apply the corrected Phase 2 exit rule in Section 7: all requirements, owner decisions, exclusions, workflows, data concepts, non-functional constraints, acceptance criteria, dependencies and downstream gates must be specified and traceable; owner acceptance then formally closes Phase 2. Provider procurement, qualified legal review, runtime security implementation and production drills remain mandatory later-phase gates, not discovery-phase prerequisites once specified.

## 5. Explicit non-authorization

This register does not authorize live form submission, customer-data storage/import, geolocation, map/geocoding calls, provider selection, mailbox/DNS changes, hosting purchases, production deployment or public service-coverage claims. No provider, legal basis, data region, retention schedule beyond DEC-BBE-010's qualified preference, or final privacy wording is invented here.

## 6. Change control

Update this register only with dated evidence and links to the canonical decision/requirement. Owner decisions must be recorded in the Decision Log and registry before dependent requirements are changed. Provider/legal evidence must identify its source and review date. Historical decisions and superseded proposals remain preserved.


## 7. M-130 — Corrected distinction: Phase 2 exit vs downstream release gates

**Important correction:** the prior register grouped requirements-discovery work and later implementation/production approvals together. That made Phase 2 appear impossible to close until provider procurement, qualified legal review, mailbox configuration, physical database, security implementation and production operations existed. Those are real mandatory gates, but they belong to later architecture, integration, testing and release phases. They are not prerequisites to completing the Phase 2 discovery artifact once their requirements and evidence dependencies are specified.

### 7.1 Gate classification

| Gate | Phase 2 discovery deliverable | Phase 2 state when documented | Downstream gate remains mandatory |
|---|---|---|---|
| G-01 Copy/layout | Bilingual draft, three-area sitemap and design constraints documented | READY FOR PHASE 3 REVIEW | Owner editorial/layout approval before publication (Phase 3) |
| G-02 Previous Work | Evidence and permission rules; empty/withheld fallback | CLOSED FOR RELEASE-1 SCOPE | Actual evidence/permission only if entries are published |
| G-03 Problem taxonomy | Bilingual 13-choice proposal, required selection, “Other” disabled unless accepted | READY FOR PHASE 3 EDITORIAL REVIEW | Final labels/interaction approval before public form activation |
| G-04 Validation | Field contract and 20 synthetic boundary cases in Specification 31 §43 | REQUIREMENTS SPECIFIED | Implemented server controls and synthetic endpoint tests before activation |
| G-05 Privacy | Data inventory, purpose candidate, flow alternatives, rights/notice checklist and no-processing boundary | REQUIREMENTS SPECIFIED; LEGAL REVIEW OPEN | Qualified legal/privacy review and owner processing approval before live data |
| G-06 Provider | Vendor-neutral provider/API/idempotency/failure requirements | REQUIREMENTS SPECIFIED; PROVIDER UNSELECTED | Provider due diligence, processor terms and region before integration |
| G-07 Mailbox | Owner-only destination and delivery state/receipt distinctions | REQUIREMENTS SPECIFIED; MAILBOX EVIDENCE OPEN | MFA/recovery/domain authentication and end-to-end test before email activation |
| G-08 Location source | Hierarchy/source/licensing/coverage requirements and manual fallback | REQUIREMENTS SPECIFIED; WARD SOURCE OPEN | Authorized Ward source/licence and verified coverage before selector activation |
| G-09 Map provider | Permission-first location UX and provider requirements | REQUIREMENTS SPECIFIED; PROVIDER UNSELECTED | Provider/privacy/data-region review before map/geocoding activation |
| G-10 Customer data | Conceptual Enquiry/Customer separation, owner lookup and source rules | REQUIREMENTS SPECIFIED; CUSTOMER SOURCE OPEN | Lawful source, privacy review and approved physical schema before lookup activation |
| G-11 Admin security | Owner-only identity, User ID/password requirement and control/test list | REQUIREMENTS SPECIFIED; IMPLEMENTATION OPEN | Approved authentication/recovery design and negative security tests before Admin activation |
| G-12 Hosting | Vendor-neutral TLS, secrets, data region, cost and deployment requirements | REQUIREMENTS SPECIFIED; OWNER CHOICE OPEN | Owner/provider selection and purchase approval before deployment |
| G-13 Operations | Backup/restore, monitoring, incident, rollback and RPO/RTO requirements | REQUIREMENTS SPECIFIED; VALUES/DRILLS OPEN | Owner-approved targets and successful drills before production |
| G-14 Acceptance | Requirements-level acceptance criteria and evidence matrix | REQUIREMENTS SPECIFIED | Runtime, accessibility, security, compatibility and performance results before release |
| G-15 Authorization | Explicit separation of owner acceptance of requirements, live-processing approval and production release | REQUIREMENTS SPECIFIED; OWNER SIGN-OFF REQUIRED | Separate dated approvals at implementation/production gates |

### 7.2 Corrected Phase 2 exit criteria

Phase 2 may be marked **READY FOR OWNER ACCEPTANCE** when the completion evidence in Specification 31 §44 is present, the requirement traceability validator passes, the source/lifecycle audits pass, all known contradictions have a disposition, and no accepted owner decision is reopened. The phase is formally **CLOSED at 100%** only after the owner explicitly accepts the complete Phase 2 requirements baseline.

Provider selection, qualified legal/privacy conclusions, mailbox/DNS evidence, Ward source access, physical database, MFA recovery, hosting purchase, runtime security tests, backup drills and production release remain mandatory downstream gates. They must not be falsely marked complete, but they no longer hold the discovery phase open merely because implementation has not begun.

### 7.3 M-130 evidence checklist

- [ ] All 18 WREQ requirements have one canonical definition, approval state, acceptance criteria, dependencies and implementation/release state.
- [ ] DEC-BBE-001–017 are reconciled and superseded proposals are clearly historical.
- [ ] OI-00 and OI-01–OI-11 each have one current disposition.
- [ ] Public and internal scope boundaries, exclusions and no-fabrication rules are explicit.
- [ ] Enquiry fields, validation, problem choices, location hierarchy, Admin/customer lookup and failure states are testable.
- [ ] Data concepts, source-of-truth and privacy boundaries are explicit; physical schema remains unclaimed.
- [ ] Security, hosting, operations, accessibility and acceptance requirements are documented with downstream evidence owners.
- [ ] All data-source gaps and licensing exceptions are traceable; no hierarchy is invented.
- [ ] Validators and full suite pass; no unresolved critical contradiction remains.
- [ ] Owner accepts the Phase 2 baseline (formal closure condition).


## 8. Phase 3 scope update — DEC-BBE-019 (2026-12-29)

Phase 2 remains closed under DEC-BBE-018. DEC-BBE-019 is a Phase 3 owner direction: add a public Services experience and use a premium, colourful, 3D/immersive, accessible and easy-to-use visual direction. It also clarifies that website coding is deferred while website documentation/design continues. Phase 3 must complete the service inventory publication matrix, bilingual service content, detailed visual system, responsive/accessible motion rules, page/section architecture and acceptance criteria before coding. Existing legal/privacy/provider/location/licensing/runtime/release gates remain in their owning phases.

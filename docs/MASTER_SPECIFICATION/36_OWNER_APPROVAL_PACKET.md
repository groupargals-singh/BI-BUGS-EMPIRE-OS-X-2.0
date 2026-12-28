# BI-BUGS EMPIRE OS-X 2.0 — OWNER APPROVAL PACKET

**Document ID:** BBEOSX-OWNER-APPROVAL-36
**Packet state:** OWNER-ACCEPTED DOCUMENTATION PACKAGE (DEC-BBE-013); PHASE 1 CLOSED
**Prepared:** 2026-12-27
**Authority:** Canonical Decision Log, Specifications 31–35, and the project owner
**Purpose:** Consolidate only the remaining owner decisions and evidence gates so the project can close Documentation Phase 1 without repeatedly reopening already-settled matters.
**Specification status:** OWNER-ACCEPTED DOCUMENTATION PACKAGE — PHASE 1 CLOSED; PRODUCT DETAILS DEFERRED
**Implementation status:** NOT APPLICABLE — DOCUMENTATION / GOVERNANCE ARTIFACT ONLY
**Testing status:** DOCUMENTATION INTEGRITY AND PROJECT TESTS — SEE M-101 VERIFICATION
**Production status:** NOT APPLICABLE — NOT A PRODUCT RELEASE ARTIFACT

---

## 1. How to use this packet

This packet is a review aid. It does not create approvals, legal conclusions, service claims, or production authorization.

For each item, the owner may:
- **APPROVE AS WRITTEN** — only the exact proposed scope in that row becomes approved.
- **EDIT** — provide replacement wording or values; the edited version remains unapproved until confirmed.
- **DEFER** — record the item as future scope and keep it out of the current release.
- **NOT APPLICABLE** — record the reason and evidence.

DEC-BBE-012 records the owner's explicit acceptance of the eleven conservative Release-1 defaults presented for review, with unresolved detail deferred. This approval is limited to the exact baseline and boundaries recorded in DEC-BBE-012; it does not approve personal-data processing, legal conclusions, external purchases, DNS/hosting actions, implementation of gated workflows, or production release.

## 2. Decisions already made — do not ask again

| Decision | Current authoritative state | What it does not approve |
|---|---|---|
| DEC-BBE-002 | Build a new official BI-BUGS website from scratch. | Domain, DNS, hosting, budget, or production publication. |
| DEC-BBE-003 / WREQ-GEO-001 | India States/UTs and cities plus a separate International/World country selector are approved as a future capability. | Release-1 implementation, service availability, or geographic coverage. |
| DEC-BBE-004 / DEC-BBE-005 | Owner-declared initial areas and selected districts are recorded in the controlled register. | Per-service operational coverage. |
| DEC-BBE-006 | Supplied Morena address text is recorded. | Coordinates, map pin, opening hours, or emergency response claims. |
| DEC-BBE-007 / WREQ-CJ-002 | Enquiry-form presence is required in the first official release alongside phone/email contact. | Fields, personal-data processing, privacy notice, submission workflow, or operational status. |
| DEC-BBE-008 | Fertilizer/khad-bhandar shops, stores, godowns and fertilizer-stock treatments/inspection/fumigation are excluded. | Availability or publication of any other candidate service. |
| DEC-BBE-009 | The project owner is the sole owner/founder and sole authorized enquiry handler; the sole designated enquiry destination is bibugspest24@gmail.com. | A third-party processor, alternate recipient, staff access, or a tested secure delivery path. |
| DEC-BBE-010 | Customer enquiry records are intended to be retained long-term, with no automatic time-based deletion. | Permission to collect data before privacy/security controls; it does not override law or customer rights. |
| DEC-BBE-011 / WREQ-WEB-001 | Release 1 is limited to Contact (including enquiry-form presence), supplied Address, and evidence-backed Previous Work / Work Record. | Page copy, portfolio evidence/permissions, form processing, or launch approval. |

## 3. Owner-accepted default dispositions and deferred detail — DEC-BBE-012

The defaults below were accepted by the owner as the current Release-1 baseline under DEC-BBE-012. Their deferred details and hard approval boundaries remain controlling.

| OI | Exact unresolved decision | Conservative proposed default | Evidence / approval needed | Current effect |
|---|---|---|---|---|
| OI-01 Identity and brand | Exact public display name, logo, colours, fonts, languages and tone. | Use the source-confirmed legal/business identity as plain text only after exact display wording is confirmed. Use no invented logo, badge, certification, guarantee, statistic or brand claim. | Owner-approved display wording and supplied/authorized brand assets. | Keep brand-sensitive copy/assets unpublished. |
| OI-02 Services and claims | Whether any of the 113 candidate services are actually offered, by which delivery model, and with what evidence/coverage. | No Services page in release 1. Keep all 113 candidates internal and blocked; preserve DEC-BBE-008 exclusions. | Per-service capability, delivery model, provider evidence, compliance/safety review, coverage and public wording, approved individually. | No service availability claims. |
| OI-03 Contact and geography | Final public presentation of supplied contact channels/address; hours/emergency policy; future selector activation and per-service coverage. | Release 1 displays only owner-supplied phone/email/address text after copy confirmation. No map, hours, emergency promise, selector or service-area claim. | Owner approval of exact display text; operational evidence for any hours/emergency/coverage claim. | No location selector in release 1; selector data remains future scope. |
| OI-04 Enquiry journey | Exact form fields, requiredness, validation, acknowledgement, abuse controls and failure behavior. | Keep the approved form presence, but do not collect/transmit live personal data. Use the smallest field set only after OI-05 approval. No booking, payment, account, WhatsApp or callback promise. | Owner-approved field-by-field schema and testable workflow. | Form remains NOT IMPLEMENTED / NOT TESTED / NOT RELEASED. |
| OI-05 Privacy and customer data | Purpose, lawful basis, notice, consent if applicable, minimum fields, processors, access, rights handling, retention exceptions, backup and incident process. | No analytics/advertising trackers or unnecessary cookies. No personal-data collection until a qualified privacy review and secure processing design are complete. Retention follows DEC-BBE-010 only within legal/customer-rights safeguards. | Approved privacy notice and data-flow/retention/access/security review; applicable legal review. | Live enquiry processing remains blocked. |
| OI-06 Enquiry operations | Secure delivery and failure/retry/audit process for the sole owner recipient. | Preserve sole-owner authority and sole designated email. Do not add staff, personal email or another recipient. Do not claim email delivery until tested end-to-end. | Owner approval of delivery mechanism and tested access, failure, abuse and recovery controls. | No operational enquiry workflow. |
| OI-07 Content and portfolio | Exact copy for the three approved areas; which completed jobs may be shown; customer consent and media rights. | Publish no portfolio entry until the owner supplies genuine work evidence and confirms publication permission. If none is approved, keep the work-record area empty or withhold it. | Genuine work records, dates/details as appropriate, media rights and customer permission where identifiable. | No invented case studies, customers, photos, outcomes or testimonials. |
| OI-08 Design and accessibility | Visual direction, mobile/browser support, launch languages, accessibility target and test method. | Responsive mobile-first layout; semantic HTML; keyboard operability; visible focus; labelled controls; readable contrast; no custom brand assets until supplied. Treat WCAG 2.2 AA as a proposed target, not a conformance claim. Hindi/English language scope is approved under DEC-BBE-016; exact wording, layout and switcher/default behavior remain open. | Owner approval of visual/language direction and target; documented accessibility/browser test results. | Design remains draft; no compliance claim. |
| OI-09 Technical and hosting | Domain/DNS control, hosting provider, budget, data region, framework constraints and third-party integrations. | Static-first, minimal-dependency architecture where suitable; HTTPS required; no paid purchase, domain/DNS change, external processor or production customer-data storage without approval. | Owner confirms domain control, provider, budget, region constraints and permitted integrations. | No hosting purchase, DNS change or production deployment. |
| OI-10 Operations and release | Named operational contact, monitoring, backups/restore, incident route, release approver and rollback authority. | The owner remains the business decision authority; no production release until an explicit release checklist, monitoring/incident route, recovery and rollback responsibility are recorded and tested. | Owner confirms named roles/contact route and accepts operational readiness evidence. | Production status remains NOT VERIFIED / NOT RELEASED. |
| OI-11 Acceptance and package sign-off | Objective documentation and release acceptance criteria; explicit package acceptance. | Require approved scope/copy, accurate contact/address, genuine portfolio evidence or intentional empty state, privacy/security clearance before any live form processing, accessibility/browser tests, no unapproved claims, and a documented rollback/release decision. | Owner accepts the criteria and then explicitly accepts the documentation package; release approval is separate. | Documentation gate remains pending until recorded acceptance. |

## 4. Source-data and licensing gates — future selector scope

The India/International selector is not part of release 1 under DEC-BBE-011. Therefore, unresolved geographic reference-data licensing and crosswalk exceptions do not justify publishing a selector or block the three-area page structure itself.

They remain mandatory before a future release may publicly redistribute or depend on the affected datasets:
- Capture the resource-specific licence metadata or written publisher confirmation for the official OGD LGD Local Bodies resource.
- Confirm public-use terms for the direct LGD hierarchy snapshot.
- Confirm redistribution rights for the third-party ULB archive; otherwise do not redistribute it.
- Retain GeoNames CC BY 4.0 attribution and verify the required attribution wording.
- Check applicable UN M49 reuse terms before making a licence conclusion.
- Resolve the 577-row source exception register and 119,416 place records without an LGD district code only with authoritative evidence; do not infer assignments.
- Keep all geographic selections distinct from per-service operational coverage.

Internal reference use, public redistribution and customer-facing selector publication are separate permissions. No public dataset publication is authorized by this packet.

## 5. Release-1 scope freeze

The only approved public areas are:

1. **Contact** — owner-approved contact channels and the presence of an enquiry form. The form remains non-operational until privacy, security, hosting and end-to-end tests pass.
2. **Address** — the exact owner-supplied Morena address text; no inferred map pin, coordinates, hours or coverage.
3. **Previous Work / Work Record** — genuine, owner-supplied, publication-authorized completed-work evidence only. An empty/withheld state is acceptable until evidence exists.

Explicitly outside release 1: separate Home, About, Services, Service Areas/location selector, FAQ/pest-information, staff portal, customer account, booking, payments, WhatsApp, live chat, public pricing, testimonials/reviews, and unverified service or coverage claims. Additions require a new owner decision and traceable requirement.

## 6. Documentation completion gates

Documentation Phase 1 must not be marked 100% until all applicable items below have evidence:

- [ ] Remaining OI-01–OI-11 decisions are approved, edited, deferred or marked not applicable with an explicit owner disposition.
- [ ] Every approved product decision has an atomic WREQ record, acceptance criteria, dependencies, risk/privacy impact and traceability.
- [ ] All relevant cross-document findings have a documented disposition; no unresolved contradiction is hidden.
- [ ] Dataset-specific source terms are captured for any dataset intended for public use; future-scope gates may remain explicitly deferred from release 1.
- [ ] The complete documentation verification suite passes against the final revision.
- [ ] The project owner explicitly accepts the documentation package in a dated, traceable decision.
- [ ] The no-product-coding-before-documentation-acceptance rule is preserved until that acceptance is recorded.

Documentation package acceptance does not mean the website is implemented, tested, hosted or released. Product release requires its own approved requirements and implementation evidence.

## 7. Change control and status

- This packet is a decision aid, not a decision log.
- Do not edit canonical decision statuses merely because a proposed default appears reasonable.
- Record owner answers in the canonical Decision Log first; then update the workbook, requirements, traceability audit, matrix and roadmap.
- Keep historical proposals and superseded decisions visible as history, clearly marked as such.
- Re-run decision registry, website requirement traceability, lifecycle, Markdown integrity and full test-suite checks after every accepted change.

**Current disposition (M-105):** DEC-BBE-012 records owner acceptance of all eleven conservative Release-1 default dispositions. DEC-BBE-013 records the owner's explicit acceptance of the complete Documentation Phase 1 package; Phase 1 is CLOSED at 100%. All OI-01–OI-11 groups have an explicit accepted disposition and deferred details remain gates for the relevant later work. Future selector licensing/crosswalk gates remain deferred. Package acceptance is not product implementation or production-release approval. The owner has not authorized live personal-data processing, purchases, DNS/hosting changes, or production release.


## 8. Owner-accepted baseline and deferred-detail map — DEC-BBE-012

The owner accepted the eleven conservative defaults in this packet as the current Release-1 baseline. The exact decisions and boundaries are canonical in `docs/DECISIONS/DECISION_LOG.md` under DEC-BBE-012 and are mapped in Specification 32 Section 21. No additional approval is inferred.

The accepted baseline is: plain-text public identity only; no Release-1 Services page or unverified service claims; supplied phone/email/address only; enquiry-form presence but no live personal-data processing before privacy/security approval and tests; sole-owner enquiry handling and sole company-email destination; genuine permission-backed Previous Work only (otherwise empty/withheld); responsive mobile-first semantic design with WCAG 2.2 AA as a target, not a compliance claim; static-first/HTTPS preference without purchases or DNS changes; owner-controlled release with tested monitoring, backup/recovery and rollback; and the measurable criteria below.

### Release-1 acceptance criteria (documentation baseline)

- Public scope is exactly Contact (including enquiry-form presence), supplied Address, and Previous Work / Work Record.
- Contact presentation uses only the two owner-supplied phone numbers and `bibugspest24@gmail.com`; no unapproved recipient or response-time promise.
- Address presentation uses only the exact owner-supplied Morena text; no inferred map pin, coordinates, opening hours or service coverage.
- No public Services page, unverified service claims, fabricated credentials, testimonials, statistics or customer/job records.
- Previous Work is populated only from genuine owner-provided evidence with publication rights/permissions; otherwise it is empty or withheld.
- Enquiry form is not represented as operational and does not collect/transmit live personal data until approved fields, purpose, privacy/legal review, secure storage/delivery, access, abuse controls, retention/rights handling, failure behavior and end-to-end tests are complete.
- Layout is responsive/mobile-first, semantic and keyboard-operable with visible focus, labelled controls and readable contrast; WCAG 2.2 AA target is verified by recorded tests before any conformance statement.
- No paid purchase, DNS change, external processor, hosting commitment or production deployment without separate owner approval.
- Monitoring, incident handling, backup/restore and rollback are documented and tested before production release.
- Documentation package acceptance and production release are separate explicit approvals.

### Still deferred — not blockers to recording the accepted baseline

Exact form schema/privacy notice/lawful basis/consent and live processing; per-service capability/coverage/claims; final brand assets, visual tokens and language; portfolio evidence/permissions; domain/DNS/hosting provider/budget/data region; operational contacts and implementation evidence; future selector dataset licences and crosswalk resolution. These remain hard gates before the corresponding feature or release is undertaken.


## 9. Documentation Phase 1 package acceptance — DEC-BBE-013

The Project Owner explicitly accepted the complete Documentation Phase 1 package (“Ha”) on 2026-12-27. The acceptance is recorded canonically in `docs/DECISIONS/DECISION_LOG.md` as DEC-BBE-013. Documentation Phase 1 is CLOSED at 100% in the completion matrix and project tracker. The acceptance applies only to the documentation deliverable and the scope/boundaries already recorded. It does not authorize product implementation beyond approved detailed requirements, live personal-data processing, purchases, DNS/hosting changes, or production release.


## 10. Phase 2 owner-approved enquiry schema and responsive design direction — DEC-BBE-014

On 2026-12-27 the owner accepted the proposed six-field enquiry inventory and high-level design direction. The canonical decision is DEC-BBE-014; the traceable requirements are WREQ-CJ-004 (Name, Mobile number, optional Email, City/District, Pest-control problem, Message) and WREQ-UX-001 (modern, professional, mobile-first responsive direction). DEC-BBE-015 subsequently approves Name, Mobile number and Pest-control problem as required; City/District and Message as optional. Email remains optional. Detailed validation and privacy/processing remain gated. The owner-only enquiry handler and sole destination remain governed by DEC-BBE-009. No live customer-data collection/transmission/storage, email integration, privacy/legal approval, or production release is authorized. Purpose/lawful basis, privacy notice/consent, secure data flow, validation, abuse/failure controls, rights handling and end-to-end tests remain mandatory gates.



## 11. Release-1 atomic content and evidence acceptance matrix — M-107 (2026-12-27)

The following matrix converts the already accepted DEC-BBE-009, -011 and -012 baseline into testable content boundaries. It does not create new owner decisions or claim implementation.

| Requirement | Pass condition | Required retained evidence | Fail/block condition |
|---|---|---|---|
| WREQ-ID-001 | Exact plain-text identity only | Rendered-page text check; asset inventory | Different legal name, unapproved logo/credential/claim |
| WREQ-CNT-001 | Exactly the supplied two phone numbers and sole company email; owner-only handling | Rendered text and link-target check; recipient/access configuration review before processing | Added recipient/number, incorrect value, unsupported hours/emergency/response promise |
| WREQ-ADDR-001 | Exact supplied Morena head-office text only | Rendered text comparison | Invented map pin, coordinates, hours, branch or service coverage |
| WREQ-WORK-001 | Every displayed record has owner-provided evidence and explicit publication permission; otherwise empty/withheld | Per-item evidence reference and permission record, reviewed before publication | Any fabricated/unsupported item or identifiable customer media without permission |
| WREQ-CJ-004 | Exactly six approved field concepts; email optional; other requiredness not guessed | Form inventory and requirement trace | Extra fields, inferred requiredness, or live data processing before privacy/security gates |
| WREQ-UX-001 | Modern/professional/mobile-first responsive structure; semantic and keyboard-accessible controls | Viewport/browser matrix, keyboard test, contrast measurements and accessibility report | Horizontal overflow, unlabeled controls, missing focus or untested contrast |

**Scope guard:** Only Contact, supplied Address and Previous Work / Work Record are in Release 1. The work-record area may intentionally remain empty. No service catalogue, location selector, staff portal, booking, payment, account, WhatsApp, analytics, advertising tracker or external processor is implied.

**Acceptance lifecycle:** Requirements are owner-approved definitions only. Implementation, test execution against the actual website, privacy/legal clearance, operational readiness and production release remain separate gates. Do not mark any row implemented or released based on this matrix.



## 12. Enquiry privacy and processing architecture — M-108 proposal (2026-12-27)

**Decision state:** PROPOSED ONLY; no processing approval or new owner decision.

The decision-ready data-flow options and risk controls are recorded in Specification 31 WREQ-DATA-001, Specification 32 Section 24, and Security Specification 15 Section 90.1. The options are: (A) first-party HTTPS endpoint to an owner-approved company mail provider without an application database; (B) application database plus an owner-only access interface; or (C) an external form processor. Option A is the provisional discovery recommendation only, not an owner selection. No provider, processor, data region, storage model, lawful basis, privacy notice, consent wording or delivery integration is approved.

**Hard gate:** No live personal-data collection/transmission/storage until owner and qualified privacy/legal review of purpose, lawful basis, notice/consent, field requiredness, provider/processor terms, data region, mailbox security, retention/rights, incident handling and end-to-end failure/delivery tests is complete. DEC-BBE-010's long-term retention preference remains bounded by law, customer rights, minimization, security and review. No fixed retention period is invented.

**Required evidence before processing:** approved data-flow diagram; provider and processor review; owner-only access/MFA/recovery evidence; privacy notice and rights route; retention/archive/backup plan; security test results using synthetic data; end-to-end mailbox receipt and outage/failure test; explicit owner approval of the final processing design. Until then WREQ-DATA-001 remains PROPOSED and the form remains non-operational.



## 13. Enquiry field requiredness — DEC-BBE-015 (2026-12-27)

**Owner decision: ACCEPTED — FIELD REQUIREDNESS ONLY.** The owner explicitly answered “Ha” to the M-109 proposal. WREQ-CJ-005 records: Name REQUIRED; Mobile number REQUIRED; Email OPTIONAL; City/District OPTIONAL; Pest-control problem REQUIRED; Message OPTIONAL. Detailed maximum lengths, accepted phone formats, input controls and error wording remain open.

This approval does not authorize live form processing. WREQ-DATA-001 privacy/security preconditions still block all real customer-data collection/transmission/storage. No provider, processor, legal basis, notice/consent, storage or email integration is approved.

## 14. Enquiry threat model and security evidence — M-112 (2026-12-27)

**Status:** PROPOSED SECURITY BASELINE — NO NEW OWNER DECISION REQUESTED AT THIS STAGE.

Specification 15 Section 90.2 and Testing Specification 18 Section 89.5 document a threat model and a future verification plan for the six approved enquiry fields. The model covers spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privilege. It preserves the owner-only enquiry handling and sole company-email destination.

**Owner-approved fact:** DEC-BBE-015 sets requiredness only: Name, Mobile number and Pest-control problem required; Email, City/District and Message optional.

**Still not approved:** purpose/lawful basis, privacy notice/consent, provider/processor, data region, storage/delivery architecture, security control implementation, real-data processing or production release. The threat model is a proposal, not a legal opinion or evidence of deployed controls. No live customer data may be used for testing.


## 15. Owner-only enquiry handling lifecycle — M-113 proposal (2026-12-27)

**Status:** PROPOSED FOR OWNER REVIEW — NO NEW OWNER DECISION RECORDED.

DEC-BBE-009 already establishes the project owner as the sole authorized enquiry handler and bibugspest24@gmail.com as the sole destination. The candidate manual flow is: disabled until all gates pass → provider accepted → mailbox receipt verified → owner review → owner response or awaiting visitor → owner closed. These are conceptual stages, not software statuses or an approved procedure.

No additional staff, CRM, owner portal, database, automated acknowledgement, response-time promise, escalation, reminder or alternate recipient is proposed. Provider acceptance must not be described as mailbox receipt. No real enquiry data may be collected until WREQ-DATA-001, qualified privacy/legal review, provider/mailbox security and synthetic end-to-end tests pass. DEC-BBE-010 retention preference remains controlling and subject to legal/customer rights and safeguards.


## 16. Release-1 public copy options — M-114 (2026-12-27)

**Status:** HISTORICAL DRAFT — bilingual scope later approved under DEC-BBE-016; exact wording remains under review.

Specification 32 Section 29 records English and Hindi draft options for Contact, Address and Previous Work. DEC-BBE-016 later approved both Hindi and English. M-126 Section 39 reconciles the recommended copy and proposes a simple three-section responsive layout; final editorial/layout approval remains open. The drafts use the exact owner-supplied business identity, phone numbers, email and postal address. Previous Work uses only an evidence-gated empty-state message.

**Still open:** final exact headings/body/CTA, whether the one-page anchor layout and language-control behavior are accepted, final address presentation and Previous Work empty-state wording. Do not ask the owner to re-select Hindi/English. No unverified services, claims, hours, guarantees, pricing, testimonials, map pins, service coverage or live form behavior may be added.
## 17. Release-1 acceptance checklist and verification matrix — M-115 (2026-12-28)

**Status:** PARTIALLY OWNER-ACCEPTED REQUIREMENT DIRECTION under DEC-BBE-017; residual technical criteria and all runtime evidence remain open.

Specification 32 Section 30 provides measurable acceptance criteria for Contact/form presence, exact Address, evidence-gated Previous Work, scope, mobile responsiveness, accessibility, security, browser compatibility and operational readiness. DEC-BBE-017 subsequently approved the amended acceptance direction and the explicit validation items it records. Workbook Section 30.1A maps each criterion to the relevant owner decision and separates accepted requirements from outstanding runtime evidence.

**Still open:** final copy/layout/navigation; residual technical acceptance thresholds not covered by DEC-BBE-017; supported browser/device matrix and performance targets; privacy purpose/lawful basis, notice/rights and qualified review; provider/processor/data region; mailbox security; remaining validation details and operational/security evidence; hosting and release responsibilities. Do not ask the owner to re-approve the specific requirements already recorded in DEC-BBE-017.

**Hard release gates:** no live enquiry data processing until WREQ-DATA-001 and the M-112 security gates pass; no Previous Work entry without genuine evidence and publication permission; no extra public area or unsupported claim; no hosting purchase/DNS change without approval; no production release without tested backup/recovery/rollback and explicit owner authorization. DEC-BBE-009's sole-owner handling and sole company-email destination remain unchanged.
## 18. Detailed enquiry validation and privacy-ready UX proposal — M-116 (2026-12-28)

**Status:** PROPOSED FOR OWNER AND QUALIFIED PRIVACY/SECURITY REVIEW — NOT APPROVED.

Specification 32 Section 31 is now reconciled with DEC-BBE-017. Owner-approved rules are Name required, 2–80 characters; Indian 10-digit mobile with common +91/space/hyphen formatting and no OTP; optional Email with syntax validation if supplied; optional Message maximum 2,000 characters; required selectable pest-problem choice; and bilingual accessible errors. The former M-116 Name 1–100, Mobile 10–16 and free-text problem 3–500 proposals are superseded. Email maximum 254 and locality maximum 100 remain unapproved suggestions only. Exact normalization/error copy, taxonomy/Other detail, and safe server request limits remain to be designed/tested.

**Privacy boundary:** A candidate enquiry-response purpose statement is provided for review only. It is not a legal basis or approved privacy notice. Qualified review must determine applicable law, lawful basis, notice/consent requirements, provider/processor and data region, rights route, retention/backup behavior and incident process. DEC-BBE-010's long-term retention preference remains subject to law, rights, minimization and security. No live customer-data processing is authorized.

**Owner decisions not inferred:** exact field limits and phone formats; final error wording/languages; provider/processor/data region; final privacy notice and legal basis; mailbox MFA/recovery; abuse thresholds; retention/rights procedure; operational failure handling. No external CAPTCHA, OTP, SMS, WhatsApp, tracking, analytics, attachments or extra fields are added. No form implementation or production release is approved.
## 19. Phase 2 exit-gate review — M-117 (2026-12-28)

**Historical M-117 outcome — superseded by M-130:** NOT READY FOR PHASE 2 CLOSURE. M-130 separates requirements-discovery completion from later legal/provider/runtime/production gates. The current technical baseline is READY FOR OWNER ACCEPTANCE; formal closure requires explicit owner acceptance. This does not approve live processing, a provider or production release.

**Owner decisions still needed:** (1) review M-126 recommended bilingual copy, one-page layout and language-control behavior; Hindi/English scope is already owner-approved under DEC-BBE-016; (2) finalize remaining validation details not decided by DEC-BBE-017 (normalization, error wording and unapproved optional-field/problem-detail limits); (3) choose an allowed secure enquiry delivery/provider and data-region approach after privacy review; (4) confirm domain/hosting/budget and operational responsibilities; (5) review residual M-115 technical thresholds not covered by DEC-BBE-017; the amended acceptance direction is already recorded. Portfolio evidence and permissions are required only if Previous Work entries are to be published; an empty/withheld state remains acceptable.

**Qualified review/evidence required:** privacy purpose/lawful basis, notice, rights handling and data-flow review; mailbox/provider security; end-to-end delivery, failure/recovery and abuse tests. These cannot be truthfully closed by drafting alone. No live customer data processing is authorized.

**Exit distinction:** Phase 2 completion means Release-1 requirements and their exclusions are sufficiently approved and testable. It does not mean the product is coded, hosted, legally certified or production released. See Specification 32 Section 32 for the full OI-01–OI-11 disposition table.\n

## 20. Bilingual Release-1 language decision — M-118 (2026-12-28)

**Status:** OWNER APPROVED — DEC-BBE-016.

Release 1 is bilingual: Hindi and English. The three approved public areas (Contact, Address, Previous Work) must provide equivalent, factually consistent content in both languages. This closes the launch-language selection item in OI-01/OI-08.

Exact final wording/translation, default language, language-switcher behavior, URL/navigation model, layout and legal/privacy text remain separate review/approval items. The existing English and Hindi copy in Specification 32 Section 29 remains draft material until editorially approved. No live enquiry processing or production release is authorized.

## 21. DEC-BBE-017 — Owner-approved amended Release 1 direction (2026-12-28)

**Status:** OWNER APPROVED — REQUIREMENT DIRECTION ONLY; IMPLEMENTATION AND DATA GATES OPEN.

The owner approved the amended field validation direction (Name 2–80 required; Indian 10-digit mobile with common `+91`/spaces/hyphens, no OTP; optional Email syntax check; optional Message max 2,000; bilingual accessible errors), cascading State/District/Tehsil/Ward selection, optional user-permission-based map-assisted address fill with manual fallback, selectable pest-problem options, complete public address including PIN 476001, professional/easy customer journey, owner-only User ID/password Admin Panel, owner-only previous-customer lookup by name/mobile/address, and a proper feature-specific security design.

**Implementation gates:** Exact problem-option taxonomy; official locality hierarchy coverage/licensing; map/geocoding provider and data region; exact company map coordinates; customer data source/schema/lawful basis/rights/retention; authentication/session/secrets architecture; privacy notice and qualified review; security test evidence. No customer records or credentials in Git. No staff access or public customer lookup. No live personal-data processing, location access, customer-record import, email delivery, hosting or production release is authorized by this decision.

The public Release 1 areas remain Contact, Address and Previous Work. Admin Panel/customer history are internal owner-only capabilities. DEC-BBE-017 supersedes earlier conflicting exclusions only to the extent expressly recorded in the canonical decision log.

## 22. M-120 — Proposed bilingual pest-problem options and customer journey

**Status:** DOCUMENTATION PROPOSAL; no new owner approval requested or inferred.

The proposed selectable customer-problem categories are: termites, cockroaches, rats/mice, mosquitoes, bed bugs, ants, flies, bees/wasps, wood-damaging insects, pipeline/drain/sewer pest issue, multiple pest problems, other, and not sure/need help identifying. Bilingual Hindi/English labels are recorded in Specification 31 WREQ-CJ-006 and Specification 32 Section 35. These describe customer-reported problems only; they are not a promise of treatment availability or a public service catalogue. Fertilizer/khad-bhandar is excluded. A single primary choice is proposed, with “Multiple” as a choice for more than one issue.

The proposed journey keeps Name, Mobile and problem selection required; Email and Message optional; locality/address optional until separately approved; current-location permission optional and user-initiated; manual fallback available; and all previous-customer lookup strictly owner-only. Final bilingual editorial approval and privacy/provider/security/operations gates remain open. No live personal-data processing or production submission is authorized.


## 23. M-121 — Architecture review boundary (no new owner decision requested)

**Status:** REVIEW MATERIAL; not an approval request for live processing or provider selection.

Specification 15 Section 91 and Specification 32 Section 36 define a proposed versioned location catalogue, separate address text/coordinates, user-initiated optional location assistance, enquiry/customer data separation, owner-only bounded lookup, one-owner authentication and STRIDE-aligned synthetic test gates. The design deliberately does not select a map/geocoding provider, database/hosting provider, data region, lawful basis, customer-record source/schema, MFA method, account-recovery channel or retention period. These require evidence and appropriate owner/qualified-review decisions. No live personal data, geolocation, customer import, authentication or production feature is authorized or claimed.


## 24. M-122 — Location hierarchy source feasibility finding (no decision requested)

The official OGD LGD Local Bodies snapshot has been audited. It contains District, source-labelled Subistrict, and Village coverage rows, but **zero Ward rows**. It is not a complete canonical State → District → Tehsil → Ward master. Madhya Pradesh has 727 Subistrict rows, but the source alone does not prove complete Tehsil coverage. The full reproducible audit and source checksum are recorded in Specification 35 Section 16 and data/LGD_ADMIN_HIERARCHY_COVERAGE_AUDIT_2026-12-28.json.

The requirement WREQ-GEO-002 remains owner-approved as a direction, but implementation must wait for a separately verified and appropriately licensed Ward source and validated Tehsil hierarchy/crosswalk. No substitute data, provider, public location selector or service coverage is approved by this finding.


## 25. M-123 — Validation decision reconciliation

The M-116 proposal is partially superseded by the owner's later DEC-BBE-017 response. Current controlling rules are: Name required, 2–80 characters; Indian 10-digit mobile with common +91/space/hyphen formatting, no OTP; Email optional with syntax validation if supplied; Message optional, maximum 2,000 characters; Pest-control problem required and selectable; bilingual accessible validation errors. DEC-BBE-015 continues to control requiredness. Do not use the superseded Name 1–100, Mobile 10–16 or free-text problem 3–500 suggestions. Email 254 and locality 100 remain proposals only. Exact normalization, final error wording, final problem taxonomy/Other behavior and remaining safe input/request limits require design and testing. This reconciliation does not authorize live personal-data processing.

## 27. M-125 — Location-source evidence and Ward access boundary (no new owner decision inferred)

Official OGD District (785 records) and Sub-District (7,151 records) snapshots have been acquired, checksum-pinned and parent-validated across 36 States/UTs. The paired audit reports zero orphan Sub-District parent codes and zero State mismatches. It also records that every Sub-District row has last_updated 2024-10-07 despite the resource metadata being updated 2026-12-28, and that 3,860 Sub-District local-language labels are blank. The data therefore requires freshness and bilingual-label review before public use.

The official LGD Ward report is interactive and CAPTCHA-protected. An NAPIX Ward API route is documented by an OpenForge integration reference, but direct publisher contract verification and authorized NAPIX credentials are still missing. No Ward dataset has been imported. The owner is not being asked to re-approve the already-approved State → District → Tehsil → Ward direction; the remaining blocker is authorized source access and verification. No provider, public selector or live location processing is approved by this evidence.

## 28. M-127 — Customer database conceptual model review boundary

Specification 09 Section 89 and Database Registry Section 20 propose DATA-0001–DATA-0012 as logical entities only. Enquiry and Customer are separate; no automatic conversion, import or fuzzy merge is allowed. Customer lookup is owner-only, server-side and bounded. Search-index leakage, encryption/key management, customer source/lawful basis, provider/data region, MFA/recovery, retention and backup/RPO/RTO remain open. The actual application database inventory remains empty; no schema, migration or live record store has been created.

## 29. M-128 — Enquiry delivery and recovery proposal review

Security Specification 15 Section 92 proposes truthful delivery states, idempotency and retry boundaries, provider/mailbox failure recovery and minimal metadata. No provider, data region, delivery API, idempotency guarantee, bounce-event contract or mailbox configuration is selected. Provider acceptance is not owner receipt. Ambiguous outcomes must not be blindly retried. No live personal-data collection/transmission, durable queue, DNS change or production activation is authorized. The owner-supplied phone numbers remain the safe public fallback.


## 30. M-129 — Consolidated owner/provider/reviewer gate register

Specification 37 now consolidates the remaining 15 gates and identifies exactly which decisions require the owner, which evidence must come from a provider/publisher, which items require qualified privacy/legal/security review, and which capabilities may be deferred safely. This avoids re-asking DEC-BBE-009–017. The owner is not asked to approve technical facts that require external evidence, and the assistant does not claim to approve legal or provider matters.

Owner action is required only where the matrix identifies an actual product/editorial/selection/authorization decision. Provider identity/terms/region/API guarantees and Ward publisher access require external evidence first. Qualified privacy/legal review is required for purpose, lawful basis, notice, rights and processing. No action in this packet authorizes live data processing or production deployment.


## 31. M-130 — Phase 2 requirements baseline acceptance

The complete Phase 2 requirements baseline is consolidated in Specification 31 Sections 43–44, with the 15-gate disposition corrected in Specification 37 Section 7. It includes the 18 WREQ requirements, all recorded DEC-BBE-001–017 decisions, OI-00/OI-01–OI-11 dispositions, the three-area bilingual Release-1 scope, owner-only Admin/customer lookup direction, State→District→Tehsil→Ward direction, enquiry field/validation rules, data-flow and delivery boundaries, conceptual data model, source/licensing exceptions, security requirements, operational requirements and synthetic acceptance criteria.

**What this acceptance means:** the business/requirements discovery baseline is accepted as the basis for Phase 3 design and subsequent architecture work. It does not approve exact final public copy, legal/privacy wording, any provider/processor, data region, mailbox/DNS configuration, physical database, live personal-data processing, customer import, geolocation activation, hosting purchase, Admin credentials or production deployment. Each remains a separate downstream approval gate.

**Formal phase closure:** the owner must explicitly accept the complete Phase 2 requirements baseline. This is distinct from DEC-BBE-013, which closed Documentation Phase 1, and does not replace later implementation or production approvals.

## 32. DEC-BBE-018 — Owner acceptance of the complete Phase 2 baseline (2026-12-28)

**Owner response:** “Ha complete Karo”, in direct response to the M-130 acceptance question.

**Accepted baseline:** The complete M-130 requirements baseline, as documented in Specifications 31 Sections 43–44 and 37 Section 7, is accepted as the authoritative basis for Phase 3 UI/UX design and later gated work.

**Phase outcome:** Phase 2 Requirements & Business Discovery is 100% COMPLETE and CLOSED under DEC-BBE-018 / M-131.

**Scope of acceptance:** This closes requirements/discovery only. Phase 3 still needs design and editorial decisions, including final bilingual copy, visual system, navigation/language-control behavior, responsive interaction details and accessibility evidence.

**Explicit exclusions:** No live personal-data collection, transmission or storage; no customer-data import; no geolocation activation; no map/email/provider selection; no Admin credentials or authentication deployment; no physical database; no hosting purchase, DNS changes, production deployment or public launch is authorized by this decision. Applicable privacy/legal, security, data-source/licensing, provider, operational and production gates remain mandatory.


## 33. DEC-BBE-019 — Website scope and immersive design clarification (2026-12-29)

**Status:** ACCEPTED — OWNER-DIRECTED SCOPE / DESIGN DIRECTION.

The owner clarified that website coding is to wait until the website's applicable rules, requirements and design documentation are complete; this does not pause website documentation or Phase 3 design work. The public site must include a Services experience alongside Contact/enquiry, Business Address and Previous Work. The visual direction is distinctive, premium, colourful, graphic-rich, modern, easy to use and mobile-first, with purposeful 3D/immersive effects where useful.

DEC-BBE-019 supersedes DEC-BBE-011's exclusion of Services and DEC-BBE-012's no-public-Services default only to the extent needed to add the Services experience. The 113-row service catalogue remains an internal candidate inventory: each public offering requires owner confirmation of capability, evidence, method/scope, applicable compliance/safety review, geographic availability, limitations and bilingual public wording. DEC-BBE-008 fertilizer/khad-bhandar exclusions remain absolute. “4D/5D” is not a literal technical claim. Accessibility, reduced-motion, performance, mobile fallback and factual accuracy remain mandatory. No website coding, live personal-data processing, provider procurement, hosting/DNS change or production release is authorized until the relevant gates pass.

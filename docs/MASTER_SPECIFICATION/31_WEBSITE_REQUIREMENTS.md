# BI-BUGS EMPIRE OS-X 2.0
# MASTER SPECIFICATION — 31
# BI-BUGS PEST CONTROL WEBSITE REQUIREMENTS BASELINE

**Specification ID:** BBEOSX-MS-31
**Specification status:** REQUIREMENTS BASELINE — READY FOR FINAL OWNER ACCEPTANCE (M-130)
**Implementation status:** PARTIAL — responsive static frontend foundation created; business workflows not implemented
**Testing status:** FRONTEND FOUNDATION TESTS PASS; REQUIREMENTS BASELINE REGRESSIONS — see project testing specification and `testing/test_m130_phase2_completion_baseline.py`
**Production status:** NOT VERIFIED — preview only; no deployment evidence
**Authority:** Master Specification
**Parent:** `00_MASTER_INDEX.md`
**Scope decision:** `DEC-BBE-001`
**Related:** `01_PROJECT_VISION.md`, `03_MASTER_BLUEPRINT.md`, `15_SECURITY.md`, `17_UI_UX_SYSTEM.md`, `18_TESTING.md`, `20_FEATURE_REGISTRY.md`, `21_MODULE_REGISTRY.md`, `22_API_REGISTRY.md`, `23_DATABASE_REGISTRY.md`, `29_RELEASE_PROCESS.md`, `30_ROADMAP_20_YEARS.md`, `99_PROJECT_PROGRESS.md`

---

## 1. Purpose

This document establishes the requirements baseline for the BI-BUGS Pest Control Services website and the business workflows directly supporting it.

It separates confirmed project scope from candidate workflows, unknown business facts, and requirements that still need the project owner's confirmation. It is deliberately not a generic website template and must not invent company details, service offerings, prices, contact information, policies, or integrations.

## 2. Controlling project scope

The controlling scope is defined by accepted decision `DEC-BBE-001`:

- BI-BUGS EMPIRE OS-X 2.0 is for BI-BUGS Pest Control Services Pvt Ltd.
- The BI-BUGS Pest Control Services website is the primary customer-facing product.
- Supporting backend, data, staff administration, communications, security, deployment, reporting, AI, and automation capabilities are in scope only when they serve the website or the company's pest-control business workflows.
- SAHIBEX and unrelated projects are excluded.
- A generic multi-industry platform is not the current delivery objective.
- Existing future architecture ideas are retained as ideas; they are not automatically approved requirements.

## 3. Confirmed facts

| ID | Confirmed fact | Evidence |
|---|---|---|
| WREQ-C-001 | The business owner is BI-BUGS Pest Control Services Pvt Ltd. | Project identity and owner record in the existing master blueprint. |
| WREQ-C-002 | The primary product is the BI-BUGS Pest Control Services website. | Project owner's explicit scope instruction; DEC-BBE-001. |
| WREQ-C-003 | The website is the primary customer-facing entry point. | Project Vision and Master Blueprint aligned under DEC-BBE-001. |
| WREQ-C-004 | Supporting technology must serve the pest-control website/business purpose. | DEC-BBE-001. |

These facts do not define the website's exact pages, wording, visual design, service catalogue, or transaction rules.

**Identity clarification:** WREQ-C-001 supports the recorded business identity `BI-BUGS Pest Control Services Pvt Ltd`. This is a source-confirmed project fact, not approval of a logo, brand system, or exact public-facing display treatment; those remain owner-review items in OI-01.

## 4. Candidate first customer journey — not yet approved in detail

The following is a historical planning candidate. The current public website scope is governed by DEC-BBE-019 / WREQ-SRV-001 together with the retained Contact, Address and Previous Work requirements.

1. A visitor opens the BI-BUGS website.
2. The visitor reads company and pest-control service information approved by BI-BUGS.
3. The visitor uses a contact or service-enquiry path confirmed by BI-BUGS.
4. The system validates and securely records the submitted enquiry, if enquiry capture is confirmed as the first workflow.
5. Authorized staff can review and follow up, if this staff workflow is confirmed.
6. Any acknowledgement or response channel uses only a method approved by BI-BUGS.

Do not implement this candidate until the website requirements, data fields, consent/privacy wording, staff roles, and acceptance criteria are reviewed.

## 5. Requirements still unknown — do not guess

The following information has not been established by the inspected repository documents. Each item remains **UNKNOWN / OWNER INPUT REQUIRED** until supported by an approved source.

### 5.1 Website identity and access
- Official production domain/URL. **New-build route confirmed (DEC-BBE-002, 2026-11-17); production domain/URL remains UNKNOWN / OWNER INPUT REQUIRED.** No domain or hosting provider is approved yet.
- Existing-site migration/redesign: **NOT APPLICABLE to the approved new-build route**; owner confirmed the new official website must be built from scratch.
- Approved logo, brand assets, colours, typography, imagery, and design references.
- Supported languages and exact language versions.
- Target geographic/service coverage and branch details.

### 5.2 Website information architecture
- DEC-BBE-011 / WREQ-WEB-001 historically approved Contact, supplied Address and evidence-backed Previous Work. DEC-BBE-019 now adds the public Services experience; only individually verified and owner-approved services may be published.
- Official company/about content.
- Comprehensive 113-entry candidate service catalogue is recorded in Specification 32 Section 4 following the owner direction of 2026-11-21. Individual BI-BUGS delivery capability, in-house/partner/referral status, exclusions, service geography, legal permissions, treatment descriptions, safety controls, and publishable claims remain unverified and must be owner-approved before publication.
- Approved pest information, treatment explanations, FAQs, and safety notices.
- Testimonials, certifications, licences, guarantees, and claims that may legally be published.
- Required downloads, galleries, case studies, or educational content.

### 5.3 Customer actions
- Whether the first release supports contact enquiries, service enquiries, quote requests, direct bookings, or a combination.
- Exact form fields and validation rules.
- Required contact channels and official contact details.
- Whether customers need accounts or guest access.
- Whether online prices, quotations, deposits, or payments are required.
- Confirmation messages, response-time promises, and notification channels.
- Consent, privacy notice, terms, and data-retention requirements.

### 5.4 Staff and business operations
- Staff roles and access permissions.
- Who receives, reviews, assigns, and closes enquiries.
- Whether appointment scheduling is required and its rules.
- Whether technicians need a mobile interface in the first release.
- Whether customer history, invoices, payments, inventory, AMC/renewals, or reports are required in the first release or later.
- Required audit trail and management reporting.

### 5.5 Technology and operations
- Hosting/provider and deployment target.
- Domain/DNS and existing hosting constraints.
- Required integrations (for example messaging, maps, payment, analytics, or CRM); none are assumed.
- Backup, recovery, monitoring, security, accessibility, and performance acceptance targets.
- Data residency, privacy, and applicable legal/compliance requirements.

## 6. Source-of-truth and evidence rules

- Business facts and published content must come from BI-BUGS-approved sources.
- Do not fabricate service names, treatment claims, pricing, guarantees, addresses, phone numbers, email addresses, licences, or customer testimonials.
- Keep confirmed facts, proposed ideas, assumptions, and unknowns visibly separate.
- Every accepted requirement must have a stable ID, owner/source, scope, priority, dependencies, acceptance criteria, and review status.
- A website screenshot or existing website may be used as evidence only after its source and currency are established.
- Changes to primary scope require a new owner-approved decision linked to DEC-BBE-001.

## 7. Requirements lifecycle

Use these states for each website requirement:

- `UNKNOWN` — required information is not available.
- `PROPOSED` — candidate idea awaiting review.
- `UNDER_REVIEW` — source and impact are being checked.
- `APPROVED` — BI-BUGS owner has accepted the requirement.
- `IMPLEMENTED_UNVERIFIED` — code exists but acceptance evidence is incomplete.
- `VERIFIED` — acceptance criteria pass on a recorded revision.
- `RELEASED` — included in an approved release.
- `REJECTED` / `DEFERRED` — not included now, with reason recorded.

Never promote an unknown or proposed requirement directly to implemented or released.

## 8. First requirements-capture deliverables

Before implementation planning is approved, produce:

1. Confirmed source route (RESOLVED by DEC-BBE-002: new website build) and owner-approved production domain/hosting decision; an existing-site assessment is NOT APPLICABLE to the approved new-build route.
2. Owner-approved sitemap and navigation structure.
3. Owner-approved service catalogue and publishable content sources.
4. Customer journey and exact enquiry/contact/booking decision.
5. Form fields, validation, consent/privacy wording, and data lifecycle.
6. Staff roles and enquiry handling/follow-up workflow.
7. UI/UX references, responsive and accessibility expectations.
8. First-release scope, explicit exclusions, and measurable acceptance criteria.
9. Security, deployment, backup, monitoring, and release requirements.

## 9. Acceptance criteria for this baseline

- The primary project scope matches DEC-BBE-001.
- Confirmed facts are traceable to a source.
- Unknown information is not presented as approved.
- The candidate journey is clearly labelled as unapproved until reviewed.
- No invented company content, services, prices, contacts, or integrations appear.
- Website requirements link to the Feature, Module, API, Database, UI/UX, Security, Testing, and Roadmap records as they are approved.
- Implementation status must reflect verified code and test evidence; the current static frontend foundation is PARTIAL and does not imply complete website functionality.

## 10. Current status and limitations

- Scope alignment: RECORDED in DEC-BBE-001.
- Requirements inventory: INITIAL BASELINE CREATED; detailed owner inputs remain incomplete.
- Sitemap: UNKNOWN. Service catalogue: comprehensive 113-entry candidate taxonomy recorded; individual service availability and approved public content remain UNKNOWN / OWNER VERIFICATION REQUIRED.
- Enquiry-form presence: OWNER APPROVED for first release (DEC-BBE-007), in addition to public phone/email. Exact fields, consent/privacy, retention, secure delivery and operational response remain gated; the sole authorized handler is the project owner and the sole designated destination is bibugspest24@gmail.com under DEC-BBE-009. No form is implemented. Booking/payment/account/WhatsApp remain unapproved.
- Website implementation: PARTIAL — responsive static frontend foundation exists in `frontend/`; no backend, database, enquiry, booking, payment, or staff workflow is implemented.
- Frontend foundation tests: 6 unit tests PASS; complete project-control test suite: 19 tests PASS.
- Production: NOT VERIFIED — the frontend is a development preview and is not approved for public launch.

Historical statement from the initial baseline; superseded by M-130 Sections 43–44. The current requirements baseline is ready for final owner acceptance, but it is not evidence of a working website.


## 11. Repository evidence audit — 2026-11-17

A read-only audit of the current repository working copy was completed before selecting an implementation task.

| Evidence check | Result | Requirement impact |
|---|---|---|
| Non-placeholder files in `frontend/`, `backend/`, `database/`, `deployment/`, `cloud/`, `mobile/`, `hardware/`, `ai-core/`, `scripts/`, and `testing/` | 0 files found | There is no existing application implementation in these areas to assess or safely extend. |
| Tracked implementation files across those ten areas | 0 | No existing frontend/backend/database source code is available for a migration or feature audit. |
| Brand/design assets (`png`, `jpg`, `jpeg`, `webp`, `svg`, `fig`, `pdf`) in the repository | 0 files found | No approved logo, imagery, or design reference was located in the repository. |
| Official website URL/domain, company contact details, approved service catalogue | Not found in the inspected project documentation at the time of the audit | Owner later confirmed the new-build route via DEC-BBE-002; public domain/contact details and approved service catalogue remain UNKNOWN. |
| Project documentation | Present | Documentation describes intended architecture and scope, not a functioning website. |

**Audit boundary:** This is a repository inventory, not a claim that the company has no website or brand assets elsewhere. It does not inspect private hosting accounts, domain registrar accounts, company devices, or unprovided files. A public search did not establish a verified official domain. Any external candidate must be confirmed by the project owner before it is treated as BI-BUGS property.

## 12. Historical source gate and next owner inputs

The source decision recorded in this earlier requirements baseline was resolved by the owner on 2026-11-17 through accepted decision `DEC-BBE-002`: build a new official BI-BUGS website from scratch. The decision is recorded in `32_WEBSITE_DISCOVERY_WORKBOOK.md` and passes `scripts/validate_website_source_gate.py --strict`.

Remaining inputs include approved brand assets, official public contact details, service catalogue, service area, sitemap, and first-release customer action. If website/assets are held in a private account, use an owner-approved export or scoped access route; do not share passwords or secret keys in chat or repository files.

The static frontend foundation may be developed using confirmed facts and clearly labelled placeholders. Do not implement customer data collection, booking, payment, or public claims until the owner approves the relevant content, customer journey, privacy, and operational requirements.


## 15. Public identity search follow-up — 2026-11-17

A further exact-name public web search did not establish an official BI-BUGS website/domain. A LinkedIn directory result contains a profile text entry mentioning “BI BUGS PEST CONTROL SERVICES”, but this is not proof of domain ownership, legal identity, or an official website. Other search results were unrelated directory/listing material. Therefore:

- At the time of that public-search follow-up, no official website URL/domain had been verified.
- The owner subsequently confirmed the new-build route in DEC-BBE-002; no external candidate URL was adopted as the source.
- Public domain registration/selection and contact details remain separate open decisions.

This is a limited historical public-search result, not proof that no external website exists. Do not copy third-party contact details or claims into BI-BUGS content.


## 16. Frontend foundation implementation update — 2026-11-17

The initial repository audit in section 11 predates the first frontend implementation. The current working tree now contains a static frontend shell at `frontend/index.html`, styles at `frontend/assets/css/styles.css`, and accessible mobile navigation at `frontend/assets/js/main.js`. The earlier zero-file inventory remains a historical snapshot and is not the current inventory.

The preview contains only the confirmed company name and clearly marked pending content. It currently has no enquiry form, booking, payment, customer-data collection, public contact details, approved service descriptions, backend, database, or deployment. The owner subsequently approved an enquiry form for the first release (DEC-BBE-007); it is not implemented and its data schema/privacy/handling gates remain open. See `frontend/README.md` for local preview instructions and `testing/test_website_shell.py` for six passing foundation checks.

## 17. Documentation review and owner-input status — 2026-11-19

This requirements baseline has been reviewed against DEC-BBE-001/002, the Discovery Workbook, UI/UX, Security, Testing, Feature/Module/API/Database registries, Release Process, and current repository inventory.

**Confirmed:** BI-BUGS Pest Control Services website is the primary product; the owner selected a new website build from scratch; a limited static frontend shell exists as a preview foundation.

**Still unknown and requiring owner evidence:** approved legal/display name and brand assets; service catalogue and publishable treatment claims; per-service geography; business hours; sitemap and page content; exact enquiry form fields and requiredness; privacy/consent/retention; secure form destination/storage; staff roles and enquiry handling; language/accessibility expectations; domain/DNS/hosting/provider/budget; analytics/integrations; operational and release owners. Owner has approved enquiry-form presence plus public phone/email contact (DEC-BBE-007); the form is not yet specified or implemented.

The first-release enquiry-form presence is now owner-approved as `WREQ-CJ-002` (DEC-BBE-007); the rest of the customer journey and candidate sitemap remain proposals, not approved requirements. The workbook is the capture mechanism; once a decision is accepted, transfer it into a stable `WREQ-*` requirement with source, owner, scope, priority, acceptance criteria, dependencies, risk, and lifecycle. Link only justified feature/module/API/data/test records. No registry should be populated from assumptions.

**Review result:** Scope and unknowns are internally consistent. This document is not complete for implementation planning until the owner supplies and accepts the required business inputs and measurable first-release acceptance criteria.


## 18. Requirement record template and owner approval evidence — 2026-11-19

No new business requirements are created from unknown workbook fields. When an owner decision is received and approved, add one record using this minimum schema:

| Field | Required content |
|---|---|
| Requirement ID | Stable unique `WREQ-*` identifier |
| Title / statement | One testable requirement, with one primary outcome |
| Source / evidence | Owner statement, approved source document, or authoritative company asset |
| Approval | Approver role/name as authorized, approval date, approval status |
| Scope | Website page, customer journey, staff workflow, data or operational boundary |
| Priority | Owner-confirmed priority and rationale |
| Acceptance criteria | Observable, testable pass/fail conditions |
| Dependencies | Related requirements, policy, content, API/data or external provider |
| Risk / privacy | Data classification, security/privacy implications and mitigations |
| Lifecycle | `PROPOSED`, `OWNER_APPROVED`, `IMPLEMENTED`, `TESTED`, `RELEASED`, `PRODUCTION_VERIFIED` as evidence supports |

`RECEIVED` is not `OWNER_APPROVED`; `OWNER_APPROVED` is not `IMPLEMENTED`; implementation is not `TESTED`; test pass is not release or production verification. Do not skip lifecycle states. Keep a requirement in the workbook until its evidence and approval are traceable here.

**Current owner-approved website requirement records:** Project-level scope facts WREQ-C-001 through WREQ-C-004; geographic selector WREQ-GEO-001; enquiry-form presence WREQ-CJ-002 (DEC-BBE-007); six-field enquiry inventory WREQ-CJ-004 high-level responsive design direction WREQ-UX-001 (DEC-BBE-014), and bilingual Release-1 scope WREQ-UX-003 (DEC-BBE-016); historical three-area sitemap WREQ-WEB-001 (DEC-BBE-011), amended by Services scope WREQ-SRV-001 (DEC-BBE-019); and atomic Release-1 content/evidence boundaries WREQ-ID-001, WREQ-CNT-001, WREQ-ADDR-001 and WREQ-WORK-001 (DEC-BBE-009, -011 and -012). Historical WREQ-CJ-003 remains PROPOSED and is not the owner-approved field inventory. Privacy/data processing, residual validation details, exact copy/layout, portfolio evidence/permissions, service-specific public content and production operation remain gated.


## 19. Comprehensive candidate service catalogue direction — 2026-11-21

The owner directed: “Jo jo pest control service hoti h sab dalo isme” — include the broad range of pest-control services in the website catalogue. Specification 32 Section 4 now records 113 candidate entries: the original 71 plus 42 additional spray/application-method and pipeline/infrastructure candidates, alongside residential/general, termite/wood, commercial/institutional, rodent/vector/bird, stored-product/fabric, specialist/controlled treatments, inspection/prevention programmes, and separately labelled allied services. DEC-BBE-008 explicitly excludes fertilizer/khad-bhandar premises and fertilizer-stock treatments; generic warehouse entries must not imply this excluded work. Pipeline-related candidates include drainage/sewer lines, stormwater drains, underground utility ducts, cable conduits, HVAC/service voids, pipe racks, manholes, pump/valve chambers, pipeline corridors and associated rodent/insect proofing.

This owner direction approves the breadth of the discovery catalogue, not a factual claim that BI-BUGS provides every listed service. Before any item is promoted to an approved `WREQ-*` product requirement or published as available, BI-BUGS must confirm capability (in-house/partner/referral/not offered), service area, qualifications/permissions, treatment and safety controls, exclusions, and exact approved customer-facing wording/claims. Specialist fumigation and wildlife-related entries require additional qualification/legal checks; disinfection, sanitization, water-tank cleaning, drain/sewer cleaning and weed management are separately labelled allied/adjacent services, not silently represented as core pest control.

**Acceptance boundary:** Catalogue taxonomy captured: COMPLETE for the owner-directed discovery task. Individual service approvals and claims: PENDING. No service booking, pricing, guarantees, treatment instruction, or public availability is implied.


## 19A. Owner-directed fertilizer / khad-bhandar exclusion — 2026-12-27

**Decision:** DEC-BBE-008 — ACCEPTED. Fertilizer shops/stores (khad bhandars), fertilizer godowns and fertilizer-stock/commodity pest treatment, inspection and fumigation are excluded from BI-BUGS service scope.

**Requirement boundary:** Generic warehouse/godown, stored-grain, food-commodity and eligible storage pest-control candidates must explicitly exclude fertilizer premises and stock. Do not infer fertilizer-store service from generic warehouse wording. Other candidate services remain subject to per-service capability, provider evidence, coverage, safety/compliance, owner approval and public-content approval.

**Scope note:** This is an explicit service exclusion, not a removal of all warehouse, grain-storage or food-storage pest management.

## 20. Service catalogue capability and publication controls — 2026-11-23

Specification 32 Section 4 now maintains a per-service control record for all 113 candidate entries: delivery model, non-secret provider evidence, confirmed coverage, compliance/safety review, owner service approval, exact public-content approval, and website publish status. All 113 entries default to `UNKNOWN` / `PENDING` / `BLOCKED`; this is intentional until evidence is supplied.

Allowed delivery models are `IN_HOUSE`, `APPROVED_PARTNER`, `REFERRAL_ONLY`, `NOT_OFFERED`, and `UNKNOWN`. An item may be marked `APPROVED_FOR_PUBLICATION` only after provider evidence, confirmed coverage, compliance/safety approval, owner approval, and exact public-content approval are recorded. `NOT_OFFERED` must remain blocked. Referral-only entries must be visibly described as referral/coordination, not as BI-BUGS in-house treatment.

A read-only gate validator is provided at `scripts/validate_service_catalogue.py`, with unit tests in `testing/test_validate_service_catalogue.py`. Run `python scripts/validate_service_catalogue.py --strict`. A PASS proves catalogue row integrity and approval-gate consistency only; it does not independently verify submitted evidence, authorize a service, or approve a public claim.


## 21. Owner-approved geographic selector scope — 2026-11-23

**Requirement ID:** `WREQ-GEO-001`
**Title:** India-wide and international location selection
**Source / approval:** Explicit project-owner instruction received 2026-11-23: “All India sabhi rajy or sabhi Sahar or ek agal se world ke desh ka option bhi rajhnA.”
**Approval:** `OWNER_APPROVED` for selector scope only; approval date 2026-11-23.
**Scope:** Owner-approved future location-selection scope, subject to a later release decision and the separately approved customer journey and privacy requirements.
**Priority:** Approved as a future capability scope only; explicitly DEFERRED FROM RELEASE 1 by DEC-BBE-011. It is not part of the current three-area Contact / Address / Previous Work release.

**Requirement statement:** If a later owner-approved release includes a location-selection experience, it shall provide an India option that supports selection/search across all Indian States and Union Territories and their cities, and a separate `International / World` option that allows selection of a country. The international selector is distinct from the India selector.

**Release-1 supersession:** DEC-BBE-011 excludes a separate Service Areas page and location selector from the first release. Preserve this requirement as approved future scope, but do not expose or implement the selector in release 1.

**Acceptance criteria:**
- India is a distinct selectable geographic scope.
- The India location data model supports every Indian State and Union Territory and cities within them; do not limit the design to the company's current operating locations.
- `International / World` is a separate option and supports country selection.
- The selected location is treated as a customer-provided/requested location, not as evidence that BI-BUGS serves it.
- The UI must not display “service available” for a location unless active coverage is independently confirmed for the requested service and that service passes the catalogue publication gate.
- Unknown, unsupported or unconfirmed coverage must be labelled as requiring confirmation; do not imply nationwide or worldwide operational presence.
- The selector's eventual use in an enquiry form remains subject to OI-04 customer-journey approval and OI-05 privacy/data approval.

**Dependencies:** Specification 32 OI-03; per-service confirmed-coverage and publication controls in Specification 32 Section 4.9; OI-04 customer journey; OI-05 privacy/data.

**Risk / privacy:** Do not collect more precise location data than the approved customer purpose requires. Country/state/city selection alone does not authorize geolocation or precise address collection.

**Lifecycle:** `OWNER_APPROVED` — requirement definition only; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.

**Explicit non-approval:** This requirement does not assert that BI-BUGS currently serves every Indian city/state or any country outside India. Actual service locations, exclusions, response capacity, branch presence and partner coverage remain unconfirmed.


## 22. Owner-provided active-area and public-contact inputs — 2026-11-23

**Source:** Explicit owner instruction received 2026-11-23.

**Owner-declared active geographic areas for a future location experience (NOT RELEASE 1):** DEC-BBE-011 excludes a separate Service Areas page and location selector from the first release. The following historical owner selections remain reference inputs for a later approved location experience only.
- Madhya Pradesh: the owner selected the **Chambal, Gwalior, Bhopal and Indore administrative divisions**, and instructed that every district within each selected division be selected. The current official division-to-district mapping used for this register is: **Chambal** — Morena, Bhind, Sheopur; **Gwalior** — Gwalior, Shivpuri, Guna, Ashoknagar, Datia; **Bhopal** — Bhopal, Sehore, Raisen, Rajgarh, Vidisha; **Indore** — Indore, Dhar, Jhabua, Alirajpur, Barwani, Khargone, Khandwa, Burhanpur. Total: 4 divisions and 21 districts.
- Rajasthan: Jaipur, Jaisalmer and **Dholpur district**.
- Uttar Pradesh: Agra district.
- Earlier transcribed strings `Sambhav` and `Bolpur` are not added as separate selections; the owner has now explicitly specified the four MP divisions and Rajasthan district Dholpur. No guessed city mapping is retained.

**Inactive by default:** All other Indian cities/areas and all international countries remain selectable/searchable but inactive until the owner explicitly activates them. Do not show an inactive location as a currently served area.

**Head office address supplied by owner:** Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001. This wording is captured as supplied by the owner on 2026-11-23. No latitude/longitude or map pin was supplied; do not infer coordinates. Preserve the locality wording rather than silently correcting it.

**Public contact channels supplied by owner:** Phone `7049967806`, phone `7869120139`, email `bibugspest24@gmail.com`. Phone-number publication is approved by the owner's instruction. WhatsApp integration/links, messaging consent, business hours and emergency-response promises are not approved by this input.

**Publication boundary:** These are owner-declared geographic areas for the website, not independent proof of every treatment/service's availability. The per-service catalogue evidence, compliance/safety and content approval gate remains mandatory before advertising a particular service as available in any area.

**Lifecycle:** Owner input captured; website implementation NOT STARTED under the documentation-first project gate. Map pin/coordinates, business hours and emergency policy remain pending.


## 23. Owner-confirmed division and district selections — 2026-11-23

**Owner instruction:** Select the Chambal, Gwalior, Bhopal and Indore divisions of Madhya Pradesh and select every district under those divisions; additionally select Dholpur district in Rajasthan. This supplements the earlier selected Rajasthan districts Jaipur and Jaisalmer and Uttar Pradesh district Agra.

| State | Selected division | Selected districts | Count | Selection status |
|---|---|---|---:|---|
| Madhya Pradesh | Chambal | Morena, Bhind, Sheopur | 3 | ACTIVE — OWNER SELECTED |
| Madhya Pradesh | Gwalior | Gwalior, Shivpuri, Guna, Ashoknagar, Datia | 5 | ACTIVE — OWNER SELECTED |
| Madhya Pradesh | Bhopal | Bhopal, Sehore, Raisen, Rajgarh, Vidisha | 5 | ACTIVE — OWNER SELECTED |
| Madhya Pradesh | Indore | Indore, Dhar, Jhabua, Alirajpur, Barwani, Khargone, Khandwa, Burhanpur | 8 | ACTIVE — OWNER SELECTED |
| Rajasthan | Not specified in this instruction | Dholpur | 1 | ACTIVE — OWNER SELECTED |
| Rajasthan | Existing owner selections | Jaipur, Jaisalmer | 2 | ACTIVE — PRIOR OWNER INPUT |
| Uttar Pradesh | Existing owner selection | Agra | 1 | ACTIVE — PRIOR OWNER INPUT |

**Administrative mapping evidence:** [Madhya Pradesh Government District Portal](https://mpdistricts.nic.in/index.html) lists the State's districts and divisions. The division-wise district names above are cross-checked against the [Madhya Pradesh Gazette dated 21 August 2026, Schedule II](https://mpvidhansabha.nic.in/bill_2026/ACT%20No%2011%20of%202026.pdf), which lists Bhopal, Indore, Gwalior and Chambal division district groupings. The [Rajasthan Government Medical & Health Department 2026–27 district listing](https://rajswasthya.rajasthan.gov.in/link/districtrop.php) includes Dholpur; [Rajasthan Tourism](https://www.tourism.rajasthan.gov.in/dholpur.html) also identifies Dholpur as a Rajasthan district.

**Selection semantics:** These remain owner-selected entries for a future location experience only; DEC-BBE-011 defers that selector from release 1. They do not prove that every BI-BUGS service is operationally available in every selected district. The 113-row per-service evidence, confirmed-coverage, safety/compliance, owner-approval and public-content gates remain mandatory. Other Indian districts and all international countries remain selectable/searchable but inactive until explicitly activated.

**Lifecycle:** OWNER INPUT CAPTURED; documentation updated; website UI/data implementation NOT STARTED because the Documentation Phase remains active.


## 24. Owner-provided head-office postal address — 2026-11-23

**Owner-supplied address text:**

Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001

**Use:** Head Office, BI-BUGS Pest Control Services Pvt Ltd.

**Source:** Explicit owner message received 2026-11-23: “Near railway station Manohar Nagar tussi Pura morena 476001”. The capitalization and punctuation above are normalized for readability only; locality names are retained as supplied.

**Limits:** This is an owner-provided postal/location description. No map pin, latitude/longitude, geocoding verification, building/plot number or landmark distance was supplied. Do not invent or infer these. Public website display should use the supplied text; map embed/navigation must wait for an owner-confirmed pin or verified exact coordinates.

**Lifecycle:** OWNER INPUT CAPTURED; documentation updated; frontend implementation remains NOT STARTED under the documentation-first gate.


## 25. Owner-approved first-release enquiry form presence — 2026-12-26

**Requirement ID:** `WREQ-CJ-002`
**Title:** Provide a website enquiry form alongside public phone and email contact
**Source / approval:** Explicit project-owner instruction received 2026-12-26: “Enquiry form bhi hona chahiye.” Recorded as DEC-BBE-007.
**Approval:** `OWNER_APPROVED` for the presence of an enquiry form in the first official website release only; approval date 2026-12-26.
**Requirement statement:** The first BI-BUGS official website release shall provide a customer-facing enquiry form in addition to the owner-approved public phone and email contact channels.
**Priority / rationale:** MUST for the first official website release; this is the explicit owner-selected enquiry path. Implementation and any data processing remain blocked until dependent privacy, security and operational requirements are approved.
**Acceptance criteria:**
- A clearly discoverable enquiry form is included in the approved first-release sitemap/design.
- The public phone and email contact options remain available alongside the form.
- No field, requiredness, personal-data purpose, submission destination, storage, notification, acknowledgement or response-time behavior is inferred by this requirement.
- The form must not collect or transmit personal data until the minimum field schema, purpose, privacy/consent, retention/deletion, security, destination, authorized access and handling workflow are approved and implemented.
- Do not describe the form as operational until submission, validation, abuse protection, secure delivery/storage, access controls, retention/deletion, error handling and tests pass.
- Appointment booking, payment, customer accounts, WhatsApp integration and callback/response-time promises are not approved by this requirement.
**Dependencies:** DEC-BBE-007; Specification 32 OI-05 (privacy/data) and OI-06 (staff enquiry handling); security, hosting, testing and release gates.
**Lifecycle:** `OWNER_APPROVED` — requirement definition only; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
**Explicit non-approval:** This requirement does not approve any specific personal data fields or processing method.

## 26. Historical proposed first-release website and enquiry requirements — 2026-12-26 (PARTLY SUPERSEDED BY DEC-BBE-009–011)

The owner requested sensible defaults now and review after the draft is complete. This section is a proposal; it does not silently approve privacy, legal, staff, service or hosting decisions. See Specification 32 Section 19 for the detailed proposal.

### 26.1 Proposed customer-facing scope

The older seven-page proposal is superseded by DEC-BBE-011 / WREQ-WEB-001. The approved release-1 areas are Contact (including enquiry-form presence under DEC-BBE-007), supplied Address text and evidence-backed Previous Work / Work Record. Phone and email use owner-provided details recorded in Section 22. Exact copy and portfolio evidence/permissions remain open.

### 26.2 Proposed enquiry requirement

**WREQ-CJ-003 — Minimal general enquiry form schema**
- Lifecycle: PROPOSED — owner review pending.
- Proposed fields: full name (required), mobile number (required), email (optional), State/UT (optional), city/district/locality (optional), property type (optional), pest/service of interest (optional), enquiry message (required), and a separate unticked acknowledgement linked to the privacy notice.
- Do not collect full street address, precise location, government identifiers, payment details, health details, photographs, files, account credentials or marketing preferences in the first version.
- Service selection expresses customer interest, not a promise that the service is offered in that location. Only owner-approved service entries can be displayed as available.
- No live personal data collection or transmission until purpose, notice/consent, lawful basis as applicable, retention/deletion, secure destination, staff access, abuse controls and incident handling are approved and tested.

### 26.3 Proposed handling and lifecycle

Use server-side validation, HTTPS, request-size limits, rate/abuse controls, least-privilege staff access, secure storage, auditable status changes, a success message only after durable acceptance, and explicit failure feedback. Proposed staff states are NEW, REVIEWING, CONTACT_ATTEMPTED, RESOLVED and CLOSED_WITHOUT_ACTION (reason required). The former 90-day deletion proposal is superseded by DEC-BBE-010. The owner preference is long-term retention with no automatic time-based deletion, subject to law, customer rights, minimum-data and security controls. The exact lawful data lifecycle and secure handling remain open. DEC-BBE-009 confirms the project owner is the sole authorized enquiry handler and bibugspest24@gmail.com is the sole designated destination; no other staff recipient or response-time promise is approved. Secure delivery remains gated.

### 26.4 Proposed exclusions

No direct booking, appointment calendar, payments, customer accounts, WhatsApp integration, live chat, staff portal, automated marketing, public prices, testimonials, guarantees, certifications, unsupported service claims or AI chat in the first release unless separately approved.

### 26.5 Proposed acceptance criteria

1. Proposed pages render responsively at mobile, tablet and desktop sizes.
2. Navigation and enquiry call-to-action are keyboard accessible and have visible focus.
3. Only approved business facts, service entries, coverage and imagery are published.
4. Form labels, required indicators, errors and status announcements are accessible.
5. Client and server validation reject malformed/oversized submissions.
6. Abuse controls prevent trivial automated flooding without blocking ordinary users.
7. No customer data is sent to third parties or exposed in URLs, logs, analytics or source control.
8. Only the project owner may receive/review enquiries; the official company email bibugspest24@gmail.com is the sole designated destination (DEC-BBE-009). No staff accounts or alternate recipients are authorized.
9. Retention/deletion and backup expiry are demonstrably tested.
10. Success is shown only after durable acceptance; failure is clearly communicated.
11. Privacy notice and consent wording are approved before any real personal data is collected.
12. Production release remains blocked until security, accessibility, operational ownership, domain/hosting and rollback checks pass.

These are proposed acceptance criteria, not evidence of implementation or test completion.


## 27. Website requirement traceability validation control — 2026-12-26

Run `python scripts/validate_website_requirement_traceability.py` after changing the confirmed-fact register, detailed WREQ records, owner-input workbook or canonical decision registry.

The read-only validator checks:
- confirmed-fact IDs `WREQ-C-001` through `WREQ-C-004` and detailed IDs `WREQ-GEO-001`, `WREQ-CJ-002`, historical proposed `WREQ-CJ-003`, owner-approved `WREQ-CJ-004` and `WREQ-UX-001`, proposed `WREQ-CJ-005`, `WREQ-DATA-001` and `WREQ-UX-002`, and `WREQ-WEB-001`;
- duplicate/missing detailed requirement definitions (current inventory: 19);
- explicit owner-approved status and acceptance/dependency/lifecycle markers for the nine approved detailed requirements, including NOT IMPLEMENTED / NOT TESTED / NOT RELEASED;
- DEC-BBE-007 form-presence-only scope, explicit non-approval of fields/schema/processing, and the OI-05/OI-06 privacy and staff-handling dependencies;
- proposed-only boundaries for historical `WREQ-CJ-003`, current privacy/data-flow proposal `WREQ-DATA-001`, and requiredness/validation proposal `WREQ-CJ-005`; the owner-approved six-field-only boundary for `WREQ-CJ-004`; and high-level responsive design-only boundary for `WREQ-UX-001`, plus proposed information-architecture boundary for `WREQ-UX-002`;
- OI-01–OI-11 inventory and the current partial/open status split;
- DEC-BBE-011 historical sitemap boundary as amended by DEC-BBE-019 / WREQ-SRV-001; WREQ-ID-001 identity, WREQ-CNT-001 contact, WREQ-ADDR-001 address and WREQ-WORK-001 evidence/permission gates;
- requirement references against the canonical Decision Log and Specification 25 registry.

A PASS means the current repository records are internally consistent. It does not verify the truth of business facts, grant approval, close owner inputs, populate feature/module/API/database registries, or demonstrate product implementation. The validator intentionally does not create `WREQ-*` entries from unapproved proposals.


## 28. Historical WREQ-WEB-001 — original minimal sitemap (DEC-BBE-011; amended by DEC-BBE-019)

**Requirement ID:** `WREQ-WEB-001`
**Title:** Original three-area public sitemap baseline
**Source / approval:** Explicit project-owner direction recorded as DEC-BBE-011; 2026-12-27.
**Approval:** `OWNER_APPROVED` historically for Contact, supplied Address and evidence-backed Previous Work. Historically approved scope remains intact; the exclusion of Services was later superseded only by DEC-BBE-019.
**Requirement statement:** The original public information areas were: (1) Contact, including enquiry-form presence and owner-approved phone/email; (2) supplied Morena head-office address; and (3) Previous Work / Work Record, populated only with genuine completed work supported by owner-provided evidence and explicitly approved for publication. DEC-BBE-019 adds a fourth public experience: Services.
**Retained exclusions:** No unapproved Home, About, Service Areas, FAQ/pest-information, staff portal or other marketing pages. Do not infer that the 113 candidate services are offered. Do not invent projects, customers, dates, photographs, outcomes, testimonials or portfolio metrics. If no approved work evidence is available, keep the work-record area empty or withheld. Do not publish customer-identifying material without documented permission.
**Address boundary:** Use only the supplied postal address text: Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001. No map pin, coordinates, opening hours or coverage claims are approved by this requirement.
**Acceptance criteria:** (a) Contact retains WREQ-CJ-002 and supplied contact channels; (b) Address matches the owner-provided text; (c) work records are evidence-backed and owner-approved or withheld; (d) Services is included only under WREQ-SRV-001 / DEC-BBE-019 and service-specific publication gates.
**Dependencies:** DEC-BBE-011, DEC-BBE-019; DEC-BBE-006; DEC-BBE-007; OI-01, OI-02, OI-05 and OI-08–OI-11 where relevant.
**Lifecycle:** `OWNER_APPROVED` — original sitemap baseline; partially superseded for the addition of Services only; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
**Explicit non-approval:** No page copy, portfolio items, image rights, privacy notice, form fields or personal-data processing, brand assets, final design, hosting or production launch is approved by this historical sitemap record.


## 29. Owner-approved enquiry field inventory and design direction — 2026-12-27 (DEC-BBE-014)

### 29.1 WREQ-CJ-004 — First-release enquiry form field inventory

- **Requirement ID:** `WREQ-CJ-004`
- **Title:** Use the owner-approved six-field enquiry form inventory.
- **Source / approval:** Owner confirmation “Sab sahi h” on 2026-12-27, responding to the six-field proposal; DEC-BBE-014.
- **Approval:** `OWNER_APPROVED` for field inventory only.
- **Requirement statement:** The Release-1 Contact form shall present exactly these six field concepts: **Name**, **Mobile number**, **Email address (optional)**, **City/District**, **Pest-control problem**, and **Message**. Email is optional. At the time DEC-BBE-014 was recorded, requiredness for the other five fields was intentionally unspecified; DEC-BBE-015 later sets that requiredness explicitly.
- **Acceptance criteria:** (a) exactly these six field concepts, no unapproved additions; (b) Email is optional; (c) apply the later explicit requiredness decision DEC-BBE-015; (d) do not add address, photo/file upload, property type, appointment date, payment, account, WhatsApp or tracking; (e) no live personal-data processing until OI-05/OI-06 and applicable security/hosting gates pass.
- **Dependencies:** DEC-BBE-007, DEC-BBE-009, DEC-BBE-010, DEC-BBE-014; OI-05 privacy/data, OI-06 sole-owner handling, security, hosting, testing and release gates.
- **Privacy/security impact:** These fields may contain personal information. Purpose/lawful basis, notice/consent, minimization, storage/delivery processor, encryption, access/audit, abuse protection, rights handling and failure behavior remain to be approved and tested. Sole destination remains `bibugspest24@gmail.com`; only the project owner may access/handle enquiries. This does not authorize live email integration.
- **Lifecycle:** `OWNER_APPROVED` — field inventory only; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
- **Explicit non-approval:** No personal-data collection/transmission/storage, submission endpoint/provider, acknowledgement/response-time promise or production operation is approved.

## 30. WREQ-UX-001 — Modern, professional, responsive visual direction

- **Requirement ID:** `WREQ-UX-001`
- **Title:** Use a modern, professional, mobile-first responsive visual direction for Release 1.
- **Source / approval:** Owner confirmation “Sab sahi h” on 2026-12-27; DEC-BBE-014.
- **Approval:** `OWNER_APPROVED` for high-level visual direction only.
- **Requirement statement:** Contact, Address and Previous Work / Work Record shall follow a modern, professional, mobile-first responsive design direction. Preserve semantic HTML, labelled controls, keyboard operation, visible focus and readable contrast. WCAG 2.2 AA remains an engineering target, not a conformance claim.
- **Acceptance criteria:** (a) responsive layout without horizontal overflow at mobile and larger sizes; (b) readable typography/spacing; (c) labelled controls and visible focus; (d) keyboard navigation; (e) measure contrast/accessibility during testing; (f) do not invent logo, brand palette, certification, imagery or marketing claims.
- **Dependencies:** DEC-BBE-011, DEC-BBE-012, DEC-BBE-014; UI/UX, accessibility, browser and release testing.
- **Lifecycle:** `OWNER_APPROVED` — visual direction only; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
- **Explicit non-approval:** No logo, brand palette, font, language set, final copy, imagery or WCAG conformance is approved by this high-level direction.

## 31. WREQ-ID-001 — Approved plain-text public identity
- **Requirement ID:** `WREQ-ID-001`
- **Title:** Display only the owner-approved business identity as plain text in Release 1.
- **Source / approval:** DEC-BBE-012, item 1; owner-accepted Release-1 default baseline, 2026-12-27.
- **Approval:** `OWNER_APPROVED` for the plain-text identity boundary only.
- **Requirement statement:** Where the business identity is displayed in Release 1, use exactly `BI-BUGS Pest Control Services Pvt Ltd` as plain text. Do not invent or imply a logo, certification, badge, guarantee, statistic, award or other brand credential.
- **Acceptance criteria:** (a) displayed identity text matches exactly; (b) no unapproved logo, certification, badge, guarantee, statistic or credential is rendered; (c) identity text is not altered into a different legal name; (d) any later supplied brand asset requires separate owner approval and evidence.
- **Dependencies:** DEC-BBE-001, DEC-BBE-012; OI-01; content review and release gate.
- **Lifecycle:** `OWNER_APPROVED` — content boundary only; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
- **Explicit non-approval:** No logo, palette, font, tagline, marketing claim or alternate legal/display name is approved.

## 32. WREQ-CNT-001 — Exact owner-supplied public contact channels
- **Requirement ID:** `WREQ-CNT-001`
- **Title:** Display only the two owner-supplied phone numbers and official company email.
- **Source / approval:** DEC-BBE-012, items 3 and 6; DEC-BBE-009; owner-accepted Release-1 default baseline, 2026-12-27.
- **Approval:** `OWNER_APPROVED` for these public contact values and sole enquiry destination only.
- **Requirement statement:** Release 1 Contact shall display phone numbers `7049967806` and `7869120139`, and email `bibugspest24@gmail.com`. The email is the sole designated enquiry destination and the project owner is the sole authorized enquiry handler.
- **Acceptance criteria:** (a) both phone values appear exactly as supplied; (b) the email appears exactly as supplied; (c) no additional number, recipient, staff account or personal email is introduced; (d) phone/email links, if implemented, resolve only to the corresponding supplied values; (e) no response-time, 24/7, emergency or availability promise is added; (f) no WhatsApp, messaging integration, tracking or third-party forwarding is implied.
- **Dependencies:** DEC-BBE-009, DEC-BBE-012; OI-03, OI-04, OI-06; privacy/security and release gates for any form processing.
- **Lifecycle:** `OWNER_APPROVED` — contact-content boundary only; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
- **Explicit non-approval:** This requirement does not approve opening hours, emergency response, callback commitments, messaging integration or live form delivery.

## 33. WREQ-ADDR-001 — Exact supplied Morena head-office address
- **Requirement ID:** `WREQ-ADDR-001`
- **Title:** Display only the owner-supplied head-office address text.
- **Source / approval:** DEC-BBE-011 and DEC-BBE-012, item 4; owner-supplied address dated 2026-11-23.
- **Approval:** `OWNER_APPROVED` for the supplied address text only.
- **Requirement statement:** Release 1 Address shall display: `Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001`.
- **Acceptance criteria:** (a) the displayed address matches the supplied wording; (b) no street number, coordinates, map pin, geocoded marker, opening hours, branch or service coverage is inferred; (c) no map/navigation link is added unless the owner supplies or confirms exact location data; (d) address is identified as the head-office address, not a claim of service coverage.
- **Dependencies:** DEC-BBE-011, DEC-BBE-012; OI-03; public-content and release review.
- **Lifecycle:** `OWNER_APPROVED` — address-content boundary only; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
- **Explicit non-approval:** No map pin, precise coordinates, opening hours, branch network or service-area claim is approved.

## 34. WREQ-WORK-001 — Evidence-gated Previous Work / Work Record
- **Requirement ID:** `WREQ-WORK-001`
- **Title:** Keep Previous Work empty or withheld until genuine records and publication permissions are approved.
- **Source / approval:** DEC-BBE-011 and DEC-BBE-012, item 7; owner-accepted Release-1 default baseline, 2026-12-27.
- **Approval:** `OWNER_APPROVED` for the evidence-and-permission publication gate and empty/withheld default.
- **Requirement statement:** The Previous Work / Work Record area may show only genuine completed BI-BUGS jobs supported by owner-provided evidence and explicit publication approval. Until such records are approved, the area shall remain empty or be withheld; no sample/fabricated portfolio content is allowed.
- **Acceptance criteria:** (a) every displayed record has a traceable owner-provided source; (b) job identity/details/date/location/outcome are not invented; (c) identifiable customer details and media are published only with documented permission; (d) unsupported testimonial, rating, result, metric or image is absent; (e) when no approved record exists, an empty/withheld state is used without placeholder examples that could be mistaken for real jobs.
- **Dependencies:** DEC-BBE-011, DEC-BBE-012; OI-07; evidence custody, rights/privacy review and release approval.
- **Lifecycle:** `OWNER_APPROVED` — publication gate only; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
- **Explicit non-approval:** No customer, project, photo, result, testimonial or case study is currently authorized for publication by this requirement.



## 35. WREQ-DATA-001 — Proposed enquiry privacy and secure-processing gate (NOT OWNER APPROVED)

- **Requirement ID:** `WREQ-DATA-001`
- **Title:** Prevent live enquiry personal-data processing until a complete, reviewed data-flow design is approved.
- **Status:** `PROPOSED — OWNER / QUALIFIED PRIVACY REVIEW REQUIRED`; not an accepted processing specification.
- **Source:** DEC-BBE-009, DEC-BBE-010, DEC-BBE-012, DEC-BBE-014, DEC-BBE-015; Security Specification 15 Sections 89.3 and 90.
- **Proposal only:** Treat the six approved form field concepts as the maximum candidate schema. Email remains optional; requiredness is set by DEC-BBE-015 (Name, Mobile number and Pest-control problem required; City/District and Message optional). Proposed purpose is limited to responding to the visitor's requested pest-control enquiry. This purpose wording itself requires owner and qualified legal/privacy review before use.
- **Proposed exclusions:** No marketing, newsletter, advertising, analytics, profiling, sale, unrelated reuse, geolocation, third-party sharing, government ID, exact street address, photographs/files, payment details, account credentials or health/sensitive-data request. No extra field is authorized.
- **Candidate architecture A — server-side email delivery without an application database:** Browser submits over HTTPS to a first-party server endpoint; server validates allowlisted fields and size, applies abuse controls, then sends the enquiry to the sole designated company email through an owner-approved mail provider. Avoid retaining a second application database copy. This is a proposal only; provider, processor terms, data region, mail security, delivery semantics and owner approval are unresolved. The mail provider still processes personal data and may retain message/metadata/backups.
- **Alternative B — application database plus owner-only access interface:** Not selected; adds persistent data, account/authentication, access-control, backup, deletion and attack-surface obligations. Requires separate owner approval and is not implied by the current three-area sitemap.
- **Alternative C — external form processor:** Not selected; adds a third-party processor, data-sharing and transfer/security review. Requires explicit provider and owner approval.
- **Proposed controls:** HTTPS; strict server-side allowlist/validation; request-size cap; rate limiting and abuse controls; output encoding; CSRF protection where applicable; no personal data in URLs, browser storage, analytics, public error messages, debug logs or source control; no full message-body logging; secrets outside repository; least-privilege access; provider-side MFA and recovery review; encrypted transmission and provider-supported at-rest protection; documented incident and service-failure handling; synthetic-data testing only.
- **Email delivery semantics:** A success response may be shown only after the approved delivery service has durably accepted the message for processing. Do not claim inbox delivery or owner receipt based solely on an SMTP/API acceptance response. End-to-end owner-mailbox receipt and failure/retry behavior must be tested. Never silently discard an enquiry or report success after a failed/unknown send.
- **Retention and rights:** Preserve DEC-BBE-010 exactly: owner preference is long-term retention without automatic time-based deletion, bounded by applicable law, customer rights, data minimization, security, access controls, review/archive, correction/export/restriction/deletion rights, backups and incident handling. No fixed retention period, deletion exemption or backup-expiry rule is approved here. Mailbox/provider retention and backup behavior must be reviewed before launch.
- **Mandatory preconditions:** Owner-approved purpose and field requiredness; qualified privacy/legal assessment of applicable jurisdiction and lawful basis; approved privacy notice and consent approach where required; named/approved mail provider and processor terms; data-region/transfer review where applicable; owner-only mailbox access/MFA/recovery review; retention/archive/rights/incident procedure; secure implementation; abuse/failure controls; and successful end-to-end, privacy, security and accessibility tests.
- **Acceptance criteria if later approved:** (a) no data is collected before all preconditions pass; (b) only approved fields/purpose are processed; (c) no unapproved recipient/provider; (d) no personal data in prohibited locations; (e) delivery success/failure matches tested provider semantics; (f) owner-only access is demonstrated; (g) retention and rights procedures are evidenced; (h) test data is synthetic; (i) legal compliance is not claimed without qualified review and evidence.
- **Dependencies:** DEC-BBE-009, -010, -012, -014; OI-05/OI-06/OI-09/OI-10/OI-11; Security 15 Sections 89.3/89.4/90; Testing 18; Release Process 29.
- **Lifecycle:** `PROPOSED`; `NOT OWNER APPROVED`, `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
- **Explicit non-approval:** No purpose, lawful basis, privacy wording, consent text, provider, processor, data region, storage model, email integration or live submission is approved by this proposal. No personal-data collection/transmission/storage or production operation is authorized.



## 36. WREQ-CJ-005 — Owner-approved enquiry requiredness and minimum validation boundary
**Superseding owner direction (DEC-BBE-017, 2026-12-28):** The former plain-text City/District and free-text-only Pest-control problem guidance in this historical requirement is superseded by WREQ-GEO-002 (cascading State/District/Tehsil/Ward with optional permission-based location assistance) and WREQ-CJ-006 (required selectable problem options). The six-field requiredness in DEC-BBE-015 remains controlling.


- **Requirement ID:** `WREQ-CJ-005`
- **Title:** Owner-approved minimum requiredness for the six approved enquiry field concepts.
- **Approval:** `OWNER_APPROVED` for field requiredness only under DEC-BBE-015. Detailed validation limits, phone formats and processing remain open.
- **Source:** DEC-BBE-014 and explicit owner approval DEC-BBE-015; OI-04/OI-05 remain open for detailed validation and processing.
- **Owner-approved requiredness (DEC-BBE-015):** Name REQUIRED; Mobile number REQUIRED; Email OPTIONAL (already owner-approved); City/District OPTIONAL; Pest-control problem REQUIRED; Message OPTIONAL. This requiredness is owner-approved.
- **Implementation guidance — detailed limits remain unapproved:** Name as plain text; mobile as text input accepting common formatting and optional country prefix (do not force OTP or SMS); email syntax validation only (no verification email); City/District as plain text rather than a service-availability selector; Pest-control problem as visitor-written plain text (do not invent a service dropdown); Message as optional additional notes. No files/photos or precise street address.
- **Proposed validation guardrails (not owner-approved):** Trim surrounding whitespace; reject empty values only for fields the owner approves as required; allow Unicode names and local place names; reject control characters and markup where unsafe; encode output; set conservative field length limits only after owner review; validate mobile/email on server; do not reject valid names/locality text using narrow ASCII-only rules; do not disclose internal validation details in public errors.
- **Unresolved details:** Exact maximum lengths, accepted phone-number country formats, whether City/District is free text or a future controlled list, whether Pest-control problem should be free text or a controlled list, duplicate submission behavior, error copy, accessibility announcements, and server-side request limits require owner/engineering review.
- **Privacy boundary:** No live collection/transmission until WREQ-DATA-001 preconditions pass. Requiredness approval alone cannot authorize personal-data processing. Do not add OTP, SMS, WhatsApp, CAPTCHA provider, analytics, tracking, attachments or a service-availability claim without separate approval.
- **Acceptance criteria:** (a) exactly six fields; (b) requiredness matches DEC-BBE-015; (c) Email remains optional; (d) validation accepts legitimate Unicode names/locality text and common phone formatting; (e) invalid input fails safely with accessible errors; (f) no OTP/SMS/WhatsApp or third-party CAPTCHA without approval; (g) no personal data is collected before privacy/security gates pass.
- **Dependencies:** DEC-BBE-014; OI-04/OI-05/OI-06; WREQ-CJ-004; WREQ-DATA-001; Security 15; Testing 18.
- **Lifecycle:** `OWNER_APPROVED` for requiredness only; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
- **Explicit non-approval:** Detailed input types, validation limits, phone formats and error wording are not approved by DEC-BBE-015. No live personal-data processing, storage, email integration or production operation is authorized.



## 37. WREQ-UX-002 — Proposed Release-1 information architecture and page layout (NOT OWNER APPROVED)

- **Requirement ID:** `WREQ-UX-002`
- **Title:** Proposed navigation and low-fidelity layout for the three approved Release-1 areas.
- **Status:** `PROPOSED — OWNER REVIEW REQUIRED`.
- **Source:** DEC-BBE-011 approves three areas (Contact, Address, Previous Work / Work Record); DEC-BBE-012 and DEC-BBE-014 establish conservative content and high-level responsive direction. They do not decide whether the areas are separate pages or sections.
- **Recommended layout for review:** A compact header with plain-text business identity and three navigation destinations; Contact first, supplied Address second, Previous Work / Work Record third; minimal footer. On wide screens, Contact may use a two-column composition (contact channels and enquiry form); on small screens, stack content vertically. Address remains text-only. Work Record remains empty/withheld until evidence and permissions are approved.
- **Alternative:** One single page with three anchor-linked sections instead of separate page routes. No choice is made between these alternatives by this proposal.
- **Explicit exclusions:** No hero marketing claim, service catalogue, service-area selector, map, fabricated portfolio cards, staff login, booking/payment, customer account, chat/WhatsApp, external widgets, analytics or advertising tracker.
- **Visual direction:** Modern, professional and mobile-first as already accepted at high level. Use a restrained, accessible neutral presentation as a temporary design exercise only; no final brand palette, logo, font family, imagery or visual identity is approved.
- **Language:** Hindi and English scope is owner-approved under DEC-BBE-016/WREQ-UX-003. Exact translations/editorial approval, default language, switcher behavior and URL/navigation structure remain open.
- **Acceptance criteria if approved:** (a) only the three approved areas are navigable; (b) navigation labels match the owner-approved copy; (c) Contact is usable on mobile and desktop; (d) Address is exact text without map/coverage inference; (e) Previous Work remains empty/withheld absent approved evidence; (f) no unapproved feature or marketing content appears; (g) keyboard, focus, labels, contrast and responsive tests pass.
- **Dependencies:** DEC-BBE-011, DEC-BBE-012, DEC-BBE-014, DEC-BBE-016; WREQ-WEB-001, WREQ-UX-001, WREQ-UX-003, WREQ-ID-001, WREQ-CNT-001, WREQ-ADDR-001, WREQ-WORK-001; OI-07/OI-08.
- **Lifecycle:** `PROPOSED`; `NOT OWNER APPROVED`, `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
- **Explicit non-approval:** No single-page vs multi-page choice, navigation labels, final copy, default language, switcher behavior, palette, logo, imagery or visual tokens are approved by this proposal. Bilingual Hindi/English scope itself is already owner-approved under DEC-BBE-016/WREQ-UX-003.


## 38. WREQ-UX-003 — Bilingual Hindi and English Release-1 content

- **Requirement ID:** `WREQ-UX-003`
- **Title:** Provide Hindi and English content for all approved Release-1 public areas.
- **Source / approval:** DEC-BBE-016; explicit owner decision dated 2026-12-28.
- **Approval:** `OWNER_APPROVED` — bilingual language scope only.
- **Requirement statement:** The Release-1 Contact, Address and Previous Work areas shall be available in both Hindi and English. The two language variants shall communicate equivalent, factually consistent information and preserve the exact owner-approved business identity, phone numbers, email and address.
- **Acceptance criteria:** (a) each of the three approved areas has both Hindi and English content; (b) factual claims and contact/address values match across languages; (c) no unsupported service claim, coverage, hours, guarantee, price, testimonial or portfolio record appears in either language; (d) each language variant receives editorial review before publication; (e) language selection and switching are operable by keyboard and assistive technology when interaction behavior is designed; (f) no language default, URL pattern or switcher design is assumed by this requirement.
- **Dependencies:** DEC-BBE-011, DEC-BBE-012, DEC-BBE-014, DEC-BBE-016; WREQ-WEB-001; WREQ-ID-001; WREQ-CNT-001; WREQ-ADDR-001; WREQ-WORK-001; OI-01/OI-08.
- **Lifecycle:** `OWNER_APPROVED` — bilingual scope only; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
- **Open details:** Final copy and translations, editorial approver, default language, switcher behavior, navigation/URL structure, typography and layout remain separate design/content decisions. Legal/privacy wording requires qualified review and separate approval. No live enquiry processing or production release is authorized.

## 39. WREQ-CJ-006 — Selectable pest-control problem choices and approved field validation

**WREQ-CJ-006 — Selectable pest-control problem choices and approved field validation**

- **Status:** `OWNER_APPROVED` for the selection-based interaction and the field rules explicitly accepted in DEC-BBE-017; exact problem taxonomy remains `PROPOSED` until documented and reviewed.
- **Approval:** `OWNER_APPROVED` under DEC-BBE-017 for requirement direction only.
- **Owner-approved rules:** Name required, 2–80 characters; Indian mobile required, accept 10 digits after normalization and common `+91`, spaces and hyphens; no OTP; Email optional with syntax validation; Message optional, max 2,000 characters; bilingual accessible validation errors. Pest-control problem remains required and must be easy to select from options rather than requiring the visitor to compose a description from scratch.
- **Proposed bilingual selectable problem taxonomy (M-120; customer problem labels, NOT a service catalogue):**
  1. Termites / दीमक की समस्या
  2. Cockroaches / कॉकरोच की समस्या
  3. Rats or mice / चूहे की समस्या
  4. Mosquitoes / मच्छरों की समस्या
  5. Bed bugs / खटमल की समस्या
  6. Ants / चींटियों की समस्या
  7. Flies / मक्खियों की समस्या
  8. Bees or wasps / मधुमक्खी या ततैया की समस्या
  9. Wood-damaging insects / लकड़ी को नुकसान पहुँचाने वाले कीट
  10. Pipeline, drain or sewer pest issue / पाइपलाइन, नाली या सीवर में कीटों की समस्या
  11. Multiple pest problems / एक से अधिक प्रकार के कीटों की समस्या
  12. Other / अन्य समस्या
  13. Not sure — need help identifying / पता नहीं — पहचानने में सहायता चाहिए
- **Proposed interaction:** Use a simple, keyboard-accessible single-select list/radio group for the primary issue. “Multiple pest problems” covers cases where more than one category is involved. “Other” may reveal a short optional detail field; no extra personal data should be requested. Keep the problem choice required as DEC-BBE-015/017. The bilingual labels must remain factually equivalent. This list describes what a customer may be experiencing; it does not claim that BI-BUGS offers every corresponding treatment or has availability in that customer's area. The excluded fertilizer/khad-bhandar business category is not included.
- **Still to define:** Whether the owner wants any category added/removed before public release; final Hindi editorial review; whether “Other” detail is needed; exact mobile normalization/error copy; server request-size/rate-limit thresholds. The taxonomy is a documented proposal, not a new service approval. Do not present a candidate service as a confirmed BI-BUGS service or guarantee availability.
- **Acceptance criteria:** Requiredness matches DEC-BBE-015; approved field limits and phone normalization are enforced server-side; pest problem is selectable; bilingual accessible errors are shown; no live data is processed before WREQ-DATA-001 gates pass.
- **Dependencies:** DEC-BBE-014, -015, -017; WREQ-DATA-001; security review and testing.
- **Lifecycle:** Owner-approved interaction direction; taxonomy and implementation not complete; not tested or released. No live data processing authorized. `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.

## 40. WREQ-GEO-002 — Cascading locality selection and permission-based location-assisted address fill

**WREQ-GEO-002 — Cascading locality selection and permission-based location-assisted address fill**

- **Status:** `OWNER_APPROVED` for capability direction; source coverage, map/geocoding provider and processing design remain gated.
- **Approval:** `OWNER_APPROVED` under DEC-BBE-017 for requirement direction only.
- **Requirement:** Offer cascading State → District → Tehsil → Ward selection. Populate child choices from verified, versioned source data; clearly handle unavailable or ambiguous entries and permit manual correction. Ward selection must not be claimed as complete where authoritative coverage is absent.
- **Location assistance:** An optional “Use my current location” action may request browser/device location only after a clear user action and contextual explanation. On denial, timeout or unsupported device, the form must continue with manual address entry. Map/geocoding may suggest address components, but the user must review/correct them before submission. Do not request background location or silently read location.
- **Address fields:** Capture/display complete address components and postal PIN code where available. Public business address must include the owner-supplied postal PIN `476001`. A map marker for the company address requires owner-confirmed coordinates; do not geocode or infer a pin and publish it without confirmation.
- **Open gates:** Authoritative tehsil/ward source and coverage audit; source licensing/redistribution; map/geocoding provider, processor terms and data region; permission UX; data minimization/retention; location accuracy and error behavior; privacy notice/legal review; security and accessibility tests.
- **Acceptance criteria:** Cascading hierarchy reflects verified source data; unavailable ward data is disclosed; location is requested only after user action; manual fallback/correction works; no map pin or coverage is invented; no live geolocation before privacy/security approval.
- **Dependencies:** DEC-BBE-003, -005, -006, -010, -012, -017; Specification 35; WREQ-DATA-001.
- **Lifecycle:** Owner-approved capability direction; not implemented, not end-to-end tested, not released. No live geolocation or personal-data processing authorized. `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.

## 41. WREQ-ADM-001 — Owner-only Admin Panel and previous-customer lookup

**WREQ-ADM-001 — Owner-only Admin Panel and previous-customer lookup**

- **Status:** `OWNER_APPROVED` for capability direction under DEC-BBE-017; detailed architecture and data-processing approval remain gated.
- **Approval:** `OWNER_APPROVED` under DEC-BBE-017 for requirement direction only.
- **Requirement:** Provide a non-public, protected Admin Panel. The sole administrator is the project owner, who authenticates using a unique User ID and password. No staff accounts, shared credentials, public customer lookup or unauthenticated access are authorized. Admin Panel access must not be exposed as a public sitemap destination or indexed.
- **Customer lookup:** The owner may search existing authorized customer records by name, mobile number or address and review matched prior details. Show only records actually present and lawfully held; clearly handle no match and ambiguous matches. Do not fabricate records, scrape contacts, or import data without owner-approved source and lawful/privacy review.
- **Open gates:** Customer record source and ownership; exact fields and minimum necessary data; matching/duplicate/merge/correction rules; role and account recovery; password hashing and optional MFA; secure session/cookie/CSRF controls; audit logging and access monitoring; backup/recovery; privacy notice, lawful basis, rights and retention review; data-region/hosting; end-to-end security tests.
- **Acceptance criteria:** Unauthenticated and non-owner access is denied; only owner account is provisioned; customer lookup returns only authorized existing records; credentials and personal records never enter source control; data processing remains blocked until approved.
- **Dependencies:** DEC-BBE-009, -010, -017; WREQ-DATA-001; Security Specification 15; Database 09; API 10; Testing 18.
- **Lifecycle:** Owner-approved capability direction; schema/authentication not designed or implemented; not tested or released. No live customer-record storage or processing authorized. `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.

## 42. WREQ-SEC-001 — Feature-specific security architecture and acceptance gates

**WREQ-SEC-001 — Feature-specific security architecture and acceptance gates**

- **Status:** `OWNER_APPROVED` as a required design and verification direction; individual controls are requirements to design/test, not claims of implementation or certification.
- **Approval:** `OWNER_APPROVED` under DEC-BBE-017 for requirement direction only.
- **Required design coverage:** Secure authentication and password hashing; least-privilege owner-only authorization; session lifecycle and secure cookies; CSRF protection where applicable; server-side validation and output encoding; injection resistance; rate limiting and abuse controls; secrets kept outside source control; HTTPS and encryption in transit; minimal audit events without unnecessary personal-data logging; backup/recovery; incident and account-recovery handling; dependency and configuration hygiene.
- **Acceptance evidence:** Threat-model review, control-to-threat traceability, synthetic-data tests, authorization-negative tests, session/CSRF tests where applicable, injection/output tests, rate-limit tests, secret scan, backup/recovery exercise and documented residual-risk review. No “secure”, “certified” or “compliant” claim without actual evidence and qualified review.
- **Acceptance criteria:** Each required control maps to a threat and test; negative authorization, session, injection, abuse, secret and recovery tests pass before release; residual risks are reviewed; no security certification claim is made without evidence.
- **Dependencies:** DEC-BBE-017; Security 15; Testing 18; WREQ-ADM-001; WREQ-DATA-001.
- **Lifecycle:** Design requirement accepted; controls not implemented, not tested and not released. `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.

### M-128 delivery semantics addendum — proposal only

A future implementation must distinguish server validation rejection, not-sent, provider accepted, provider rejected, delivery unknown, provider-reported delivered and bounced/failed states. Provider acceptance must never be described as owner inbox receipt or owner reading. For an ambiguous timeout, automatic retry is prohibited unless documented provider idempotency or status reconciliation proves that a duplicate cannot be created. No PII-based deduplication, silent discard, durable queue or local browser persistence is permitted by this proposal. A durable queue would require a separately approved persistent-data architecture. The only fallback contact channels remain the two owner-supplied phone numbers. This addendum does not select a provider or authorize live processing.


## 43. M-130 — Release-1 functional validation contract and boundary cases

**Status:** REQUIREMENTS BASELINE — technical defaults proposed for owner/engineering review; no personal-data processing approval.
**Controlling decisions:** DEC-BBE-009, -010, -011, -014, -015, -016 and -017.
**Purpose:** Convert the owner-approved field direction into a complete, testable, fail-closed validation contract without silently changing approved field requiredness or authorizing a live endpoint.

### 43.1 Canonical field contract

| Field | Required | Contract for design/tests | Approval boundary |
|---|---|---|---|
| Name | Yes | Unicode text; 2–80 Unicode code points after trimming leading/trailing whitespace; preserve internal spaces and valid combining marks; reject empty, control characters and markup payloads safely; never ASCII-only validate | Length is owner-approved in DEC-BBE-017; normalization/security mechanics are engineering detail |
| Mobile | Yes | Accept Indian mobile only; normalize common spaces/hyphens and optional leading +91 to a canonical 10-digit value; reject letters, extensions, multiple country prefixes, non-10-digit values and unsupported international numbers; no OTP | Indian 10-digit and accepted presentation formats/no OTP are owner-approved; canonical storage format is technical detail |
| Email | No | If blank, accept; if supplied, trim outer whitespace and perform syntax validation; proposed maximum 254 characters pending owner confirmation; no verification email | Optionality and syntax validation owner-approved; 254 limit is a proposal, not an approved business rule |
| Location | No | State → District → Tehsil → Ward IDs selected only from verified catalogue version; preserve source IDs/version; if hierarchy source unavailable or incomplete, allow manual address entry/correction; do not fabricate a Ward | Capability direction owner-approved; source, licensing, coverage and exact address-field schema remain gates |
| Pest problem | Yes | Required single primary selection from the bilingual 13-choice proposal in Section 39; “Multiple” and “Not sure” are valid choices; “Other” is a valid choice | Selection direction owner-approved; exact labels and “Other” detail are editorial/design review items |
| Other detail | Conditional / optional | Proposed only when “Other” is selected; short plain-text detail, proposed maximum 300 characters; no attachments or sensitive details prompt | Additional conditional field is NOT owner-approved; omit until explicitly accepted |
| Message | No | If supplied, max 2,000 characters; preserve meaningful line breaks; normalize CRLF/CR to LF; reject unsafe control characters; encode on output | Optionality and 2,000 limit owner-approved; normalization mechanics are technical detail |

No field beyond the owner-approved concepts is silently added. The proposed “Other detail” field remains disabled in the baseline until separately accepted. The owner-approved complete address requirement is met through the location/address design; exact address subfields and whether any are required remain a separate explicit design decision. Do not convert location selection into a service-availability promise.

### 43.2 Deterministic normalization and validation order

1. Enforce transport/body byte ceiling before parsing. Proposed JSON/form body ceiling: 16 KiB; reject larger bodies with a generic 413 response and no echo of submitted values.
2. Reject unsupported content types and malformed encodings. Require UTF-8 for text.
3. Normalize line endings in Message; trim outer whitespace from Name, Mobile and Email; do not collapse internal Name spaces or rewrite names/localities.
4. Validate required fields and field lengths against the canonical contract.
5. Normalize mobile by removing only permitted spaces/hyphens and one optional leading +91; validate exactly 10 digits after normalization. Do not accept arbitrary punctuation or infer a country code.
6. Validate supplied email syntax; do not claim mailbox existence or perform verification.
7. Validate the problem choice against the current versioned allowlist. Reject unknown/tampered option IDs; never silently map an unknown choice to “Other”.
8. Validate location IDs against the exact catalogue version and parent-child relationships. Reject forged/mismatched IDs; allow manual fallback when the source is unavailable.
9. Apply server-side abuse controls and only then invoke any approved data-flow. Client-side validation is usability support, never the trust boundary.
10. Return field-specific, bilingual, accessible errors without reflecting submitted values, internal stack traces, provider responses or sensitive identifiers.

### 43.3 Abuse-control proposal (not a live policy)

- Proposed starting point for synthetic load/security tests only: maximum 5 submission attempts per 10-minute window per network source and a short burst ceiling; tune after threat review and deployment topology are known.
- Do not persist raw IP addresses or create a durable IP history by default. If an implementation requires source-based throttling, document whether the counter is ephemeral, the proxy trust boundary, expiry, bypass resistance and privacy review first.
- No external CAPTCHA, OTP, SMS, WhatsApp, analytics, fingerprinting, advertising or third-party script is implied.
- Rate-limit rejection must not reveal whether a customer or phone number exists.
- Do not claim the proposed threshold is final, owner-approved or production-verified.

### 43.4 Boundary and negative test matrix

| Case | Input / condition | Expected result |
|---|---|---|
| N-01 | Name absent or whitespace only | Required-field error; no submission |
| N-02 | Name length 1 / 2 / 80 / 81 | Reject 1 and 81; accept 2 and 80 when otherwise valid |
| N-03 | Unicode name with valid combining marks | Accept; preserve normalized text without ASCII transliteration |
| N-04 | Name contains control characters or markup payload | Safely reject or neutralize according to output-encoding policy; never execute/render markup |
| N-05 | Mobile 10 digits | Accept canonical 10-digit form |
| N-06 | Mobile +91 plus spaces/hyphens | Accept and normalize to same canonical 10 digits |
| N-07 | Mobile 9/11 digits, alphabetic, extension, repeated +91 | Reject |
| N-08 | Email blank | Accept because optional |
| N-09 | Email malformed / syntactically valid | Reject malformed; accept syntactically valid; do not verify mailbox |
| N-10 | Message blank / 2,000 / 2,001 characters | Accept blank and 2,000; reject 2,001 |
| N-11 | Problem absent / unknown option ID | Reject; do not infer a category |
| N-12 | “Multiple” / “Not sure” / “Other” selected | Accept known option IDs; do not show Other detail field unless later approved |
| N-13 | Child location belongs to a different parent | Reject hierarchy mismatch |
| N-14 | Ward catalogue unavailable or incomplete | Manual address path remains available; never invent Ward |
| N-15 | Request body exceeds proposed 16 KiB | Reject before parsing; no values echoed or stored |
| N-16 | Client-side validation bypassed | Server independently enforces the same contract |
| N-17 | Double tap / repeated submit | UI prevents accidental repeat; server/provider idempotency behavior remains architecture-specific and is not claimed exactly-once |
| N-18 | Provider timeout / unknown outcome | Never show success; follow M-128 unknown-state rules; no unsafe automatic retry |
| N-19 | Unauthenticated Admin route / non-owner account | Deny access; no customer details disclosed |
| N-20 | Search input includes SQL/HTML/script payload | Parameterized query/output encoding; no execution; synthetic negative test |

All cases are synthetic-only until privacy, provider, security and production gates are independently approved. These cases specify expected behavior; they are not evidence that an endpoint or Admin Panel exists.

### 43.5 Form-state and accessibility contract

- States: idle; client validation error; awaiting server response (only after activation approval); server validation error; service unavailable; delivery unknown; provider accepted. No state named “delivered” unless provider evidence justifies that exact claim.
- Before activation approval, the form may be represented only as a non-operational design; no real-data submit action or false success message.
- Every control has a persistent programmatic label, visible required/optional text, keyboard operation and an associated error description.
- Error summary identifies the first invalid field and focus/announcement behavior without losing valid values.
- Hindi and English error meanings must be equivalent and must not disclose internal validation/security details.
- Respect reduced-motion settings; never rely on colour alone; maintain visible focus and accessible contrast.

### 43.6 Acceptance boundary

The requirements/validation design is complete when the above contract, 20 synthetic cases, bilingual accessible error-state requirements, M-128 delivery states and fail-closed data boundary are traceable to WREQ-CJ-004/-005/-006, WREQ-DATA-001 and WREQ-SEC-001. Passing this documentation test does not authorize live collection, storage, email transmission, geolocation, customer lookup or production use.

## 44. M-130 — Phase 2 requirements baseline and downstream gate separation

Phase 2 is Requirements & Business Discovery. Its exit question is whether the business needs, owner decisions, exclusions, functional behavior, data concepts, interfaces, non-functional constraints, acceptance criteria, dependencies and unresolved decisions are documented and traceable. It is **not** a requirement that a production provider already be purchased, a lawful basis be invented, or runtime controls be implemented before the requirements phase can close.

| Requirement domain | Phase 2 deliverable | Later gate (not a Phase 2 discovery blocker once specified) |
|---|---|---|
| Public identity/contact/address/work record | WREQ-ID-001, WREQ-CNT-001, WREQ-ADDR-001, WREQ-WORK-001 with factual and evidence rules | Phase 3 editorial approval; Phase 13 content/accessibility verification |
| Public sitemap and bilingual content | WREQ-WEB-001, WREQ-UX-001/-002/-003, draft bilingual copy and three-area navigation constraints | Phase 3 final layout, exact wording and language-control behavior; owner approval before publication |
| Enquiry fields and journey | WREQ-CJ-002/-004/-005/-006, DEC-BBE-014/-015/-017 and Section 43 contract | Phase 3 final taxonomy/interaction copy; Phase 4 privacy/security architecture; Phase 6 provider implementation; Phase 13 tests |
| Privacy/data and delivery | WREQ-DATA-001, minimal data inventory, data-flow alternatives, owner-only destination, M-128 state machine and no-processing boundary | Qualified privacy/legal review, provider/processor/data-region selection, mailbox security and live-processing approval before activation |
| Location hierarchy/map assistance | WREQ-GEO-002, State→District→Tehsil→Ward requirement, source quality/coverage/licence requirements, manual fallback | Authoritative Ward source and licensing; provider/data-region review; permission UX and security before geolocation activation |
| Admin/customer lookup | WREQ-ADM-001, owner-only role, lookup keys and conceptual Enquiry/Customer separation | Approved source/lawful basis, physical schema, authentication/recovery/MFA, hosting and synthetic security evidence before activation |
| Security | WREQ-SEC-001, STRIDE threat coverage, controls and evidence requirements | Phase 4 architecture review and implementation; Phase 13 security testing; no certification claim without independent evidence |
| Hosting/operations/release | Vendor-neutral requirements: TLS, secrets, monitoring, backup/restore, rollback, incident response, RPO/RTO to be set before deployment | Owner/provider selection, budget/purchase, deployment and operational drills in Phases 14–15 |

**Phase 2 completion evidence:** (1) DEC-BBE-001–017 are reconciled with no re-opened owner decisions; (2) all 18 detailed WREQ IDs are defined and traced; (3) OI-00 and OI-01–OI-11 have an explicit disposition; (4) Release-1 scope and exclusions are unambiguous; (5) user journeys and failure paths are specified; (6) the conceptual data model and source/ownership gaps are explicit; (7) privacy/security/operations requirements and downstream approval gates are named; (8) testable acceptance criteria exist for every in-scope capability; (9) all known source exceptions are recorded without inferred facts; (10) no unexplained critical contradiction remains; and (11) owner accepts this requirements baseline.

**Not Phase 2 completion conditions:** actual provider selection or contract, legal conclusion/lawful-basis approval, production mailbox/DNS configuration, physical database creation, live geolocation, real customer import, Admin credentials, hosting purchase, production monitoring/backup drill, deployment or release approval. Those remain mandatory gates in their owning later phases and must not be bypassed.

**Phase 2 status at M-130:** TECHNICAL REQUIREMENTS BASELINE PREPARED FOR FINAL OWNER ACCEPTANCE. The assistant can verify document completeness and consistency; it cannot sign the owner's acceptance or qualified legal/provider evidence on the owner's behalf. No product coding or live personal-data processing is authorized by this status.


## 45. WREQ-SRV-001 — Public pest-control Services experience (DEC-BBE-019)

**Requirement ID:** `WREQ-SRV-001`
**Approval:** `OWNER_APPROVED` for Services experience scope only; individual service entries remain gated.
**Acceptance criteria:** owner-verified service inventory; each published entry linked to capability/evidence/scope/safety/coverage and bilingual content approval; accessible responsive navigation and 3D fallback; no unsupported claims.
**Dependencies:** DEC-BBE-019, DEC-BBE-008; Specifications 17, 18, 32, 35 and 38; service catalogue evidence and publication gates.
**Lifecycle:** `OWNER_APPROVED` — scope direction only; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
**Status:** OWNER-APPROVED SCOPE DIRECTION; detailed service inventory and each public service entry require evidence/owner approval.

**Requirement:** The public website shall include a Services experience that clearly presents the pest-control services BI-BUGS has verified and approved for public representation. Customers shall be able to browse service categories and understand, in plain Hindi and English, the problem addressed, approved work scope/process, important limitations and how to enquire.

**Design expectations:** Distinctive premium visual presentation; purposeful 3D/immersive graphics and motion where useful; responsive category/detail layouts; accessible navigation; clear enquiry actions; optimized media; reduced-motion and non-3D fallbacks. Essential service facts must remain available as text.

**Publication gate:** A candidate service must not be presented as offered until the owner confirms capability and the record includes approved scope/method, evidence, safety/compliance review as applicable, service limitations, geographic availability and bilingual copy. The 113-row internal candidate catalogue is not a public service list. DEC-BBE-008 fertilizer/khad-bhandar premises and fertilizer-stock work remain excluded.

**Acceptance evidence:** (1) owner-approved service inventory; (2) each published service mapped to its evidence and limitations; (3) Hindi/English content review; (4) accessible category/detail navigation; (5) responsive and low-powered-device fallback tests; (6) reduced-motion, keyboard, screen-reader and contrast checks; (7) no unsupported claims or invented portfolio evidence.

**Implementation boundary:** This requirement authorizes documentation and design only until the full documentation gate is closed. It does not authorize coding, live enquiry processing, third-party services, purchases, hosting/DNS changes or production release.

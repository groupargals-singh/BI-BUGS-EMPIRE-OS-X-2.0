# Delivery Phases

**Status:** Draft phase map; no phase is declared implemented by this document.

Canonical strategy: `../MASTER_SPECIFICATION/30_ROADMAP_20_YEARS.md`; current progress: `../MASTER_SPECIFICATION/99_PROJECT_PROGRESS.md`; Documentation Phase 1 gate: `../MASTER_SPECIFICATION/DOCUMENTATION_COMPLETION_MATRIX.md`.

1. **Phase A — Documentation and owner baseline:** COMPLETE — formally accepted and closed at 100% under DEC-BBE-013 on 2026-12-27.
2. **Phase B — Requirements & Business Discovery (READY FOR OWNER ACCEPTANCE):** convert approved owner inputs into atomic, testable requirements; finish privacy/data, content/evidence, detailed design, hosting, operations and acceptance criteria. M-106 records WREQ-CJ-004 and WREQ-UX-001; M-107 records atomic identity/contact/address/work-record requirements WREQ-ID-001, WREQ-CNT-001, WREQ-ADDR-001 and WREQ-WORK-001. Privacy, detailed form validation, portfolio evidence, hosting and operations remain open gates.
3. **Phase C — UI/UX and architecture design:** finalize the approved three-area experience, responsive/accessibility specifications, threat model and minimum architecture after requirements are stable.
4. **Phase D — Website vertical slice:** after applicable requirements and architecture/security gates are approved, implement one end-to-end visitor-to-enquiry journey.
5. **Phase E — Quality hardening:** regression, security, privacy, accessibility, recovery, performance and compatibility checks.
6. **Phase F — Release readiness:** reproducible artifact, explicit owner approval, hosting/domain, monitoring, rollback, incident contact and support plan.

Exit each phase only on evidence-backed criteria. Planned work, folders, documents, and passing project-control tests are not proof of product delivery.
**M-115 Phase B update — 2026-12-28:** A proposed measurable Release-1 acceptance matrix is documented in Specification 32 Section 30 and Testing Specification 18 Section 89.8. Owner sign-off and product/runtime evidence remain required before Phase B exit or product release.
**M-116 Phase B update — 2026-12-28:** Proposed field contract and privacy/security review checklist are documented. The proposal does not close the owner/privacy/provider gates or authorize product processing.

**M-117 Phase B exit-gate review — 2026-12-28:** Specification 32 Section 32 maps OI-01–OI-11 to accepted Release-1 boundaries, deferred scope and closure evidence; Owner Approval Packet Section 19 and Testing Specification 18 Section 89.10 record required owner/reviewer actions and regression rules. Phase B remains ACTIVE and NOT READY FOR CLOSURE. Outstanding gates include final language/copy/layout, remaining M-116 validation details not superseded by DEC-BBE-017, qualified privacy/legal review, secure provider/data-region choice, mailbox/end-to-end evidence, M-115 matrix approval, and hosting/operations decisions. M-117 does not authorize live data processing or product coding.\n

**M-119 Phase 2 update — 2026-12-28:** DEC-BBE-017 and WREQ-CJ-006/WREQ-GEO-002/WREQ-ADM-001/WREQ-SEC-001 capture the owner's amended direction. Phase 2 remains active until exact option taxonomy, authoritative locality coverage/licensing, map provider/data region, customer data source/schema, qualified privacy review, security architecture/evidence and operational gates are resolved.

**M-120 Phase 2 update — 2026-12-28:** Proposed bilingual problem taxonomy and Release 1 customer journey documented. Phase 2 remains open pending final editorial review, authoritative locality coverage/licensing, provider and data-region decision, customer-record/privacy architecture, security evidence, approved delivery path and operations decisions.


**M-121 Phase B update — 2026-12-28:** Specification 15 Section 91 and Specification 32 Section 36 now define location source/version/coverage controls, customer-record separation and owner-only Admin security architecture. Phase B remains active pending source/licence, provider/data-region, lawful-basis/customer-source, recovery/MFA and qualified-review decisions. No live processing or coding is authorized.


**M-122 Phase 2 update — 2026-12-28:** Source feasibility for WREQ-GEO-002 is now measured: the pinned OGD LGD Local Bodies data has District, Subistrict and Village coverage records but no Ward records. Phase 2 remains active until source, licensing, privacy and other release gates are addressed; no incomplete selector is to be implemented as complete.


**M-123 Phase 2 update — 2026-12-28:** Reconciled owner-approved enquiry validation direction with prior proposals. Remaining normalization, exact error copy, unapproved optional-field/problem-detail limits and privacy/provider gates remain open; no live data processing or product activation is authorized.

**M-124 Phase 2 update — 2026-12-28:** OI-11 acceptance direction is partially resolved under DEC-BBE-017; residual thresholds, runtime evidence and separate production approval remain open.

**M-125 Phase 2 update — 2026-12-28:** District and Sub-District reference chain is now independently validated across 36 States/UTs. Ward data access, row freshness and bilingual-label review remain blockers before the location selector can be finalized.

**M-126 Phase 3 update — 2026-12-28:** Drafted equivalent Hindi/English copy and a proposed three-section responsive layout. Exact copy, navigation and language-control behavior remain owner-review items.

**M-127 Phase 5 update — 2026-12-28:** Logical Customer/Enquiry entities are proposed and traceable; database vendor, lawful basis, source, key management and lifecycle decisions remain open before physical schema work.

**M-128 Phase 4 update — 2026-12-28:** Delivery state, retry safety and failure recovery are specified as a proposal. No runtime email service or live-data path is implemented.


**M-129 Phase B update — 2026-12-28:** Specification 37 consolidates 15 Phase 2 gates, distinguishes owner/provider/qualified-review dependencies and identifies safe deferrals. Settled decisions DEC-BBE-009–017 are not reopened. Phase B remains ACTIVE / NOT READY FOR EXIT; no live data processing or production release is authorized.


**M-130 Phase B update — 2026-12-28:** The requirements baseline now includes the deterministic enquiry validation contract, synthetic edge cases and a corrected Phase 2/downstream gate boundary. Provider, qualified legal, mailbox, physical database, hosting and production evidence remain mandatory in their later phases but are not prerequisites to completing requirements discovery once specified. Phase B is READY FOR OWNER ACCEPTANCE; not formally closed until the owner accepts the baseline.

**M-131 Phase 2 closure — 2026-12-28:** Under DEC-BBE-018 the owner explicitly accepted the M-130 requirements baseline. Phase 2 Requirements & Business Discovery is 100% COMPLETE / CLOSED. Phase 3 UI/UX & Product Design is the next active phase. This transition authorizes design work only; downstream privacy, legal, data-source, provider, security, implementation and production gates remain separate.

**M-132 Phase 3 update — 2026-12-28:** Specification 38 now provides the Release-1 interaction blueprint for the exact three public areas, bilingual controls, enquiry form states, address, evidence-gated Previous Work, owner-only Admin conceptual screens, responsive behavior and accessibility acceptance. This is a proposal for owner review; initial language, persistence, final copy/taxonomy, visual identity and layout choices remain open. No live data processing or production approval is inferred.


**M-133 Frontend implementation update — 2026-12-28:** Built the first responsive static Release-1 website prototype with the three approved public areas, Hindi/English switcher, owner contact/address, preview-only enquiry form, and evidence-gated Previous Work. This is actual frontend code, not a design document. Backend, live form processing, Admin authentication, complete Ward data, and production deployment remain unimplemented and gated.


**M-135 owner clarification — 2026-12-29:** Website coding is deferred, not Phase 3 documentation/design. DEC-BBE-019 adds a public Services experience and premium 3D/immersive visual direction. Phase 3 must complete service-by-service publication controls, bilingual service presentation, visual design tokens/assets direction, page architecture, motion/accessibility/performance fallbacks and acceptance criteria before coding begins.


**M-136 Phase 3 update — 2026-12-29:** Added the complete 113-row service publication approval matrix and detailed templates for Services, Contact/enquiry, Business Address and Previous Work. Defined shared navigation, visual/3D asset controls, low-power/mobile fallback and proposed performance/accessibility evidence. All service candidates remain blocked pending owner capability and evidence; website coding remains deferred.

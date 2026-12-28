# BI-BUGS EMPIRE OS-X 2.0 — DECISION REGISTRY

**Specification ID:** BBEOSX-MS-25
**Status:** REVIEWED — OWNER ACCEPTANCE PENDING
**Implementation status:** NOT STARTED
**Testing status:** NOT RUN
**Production status:** NOT VERIFIED
**Authority:** Master Specification
**Parent:** `00_MASTER_INDEX.md`
**Related:** `02_ENGINEERING_CONSTITUTION.md`, `06_ENGINEERING_RULES.md`, `19_PROJECT_MEMORY.md`, `20_FEATURE_REGISTRY.md`, `21_MODULE_REGISTRY.md`, `26_IDEA_VAULT.md`, `27_CHANGELOG.md`, `99_PROJECT_PROGRESS.md`

---

## 1. Purpose

Maintain an auditable record of material product, architecture, engineering, security, data, and delivery decisions. The registry explains what was decided, why, by whom, based on which evidence, and what the decision affects.

A proposal is not binding until accepted by an authorized decision owner. Recording a decision does not prove that it has been implemented.

## 2. Scope

Record decisions that affect project direction, architecture boundaries, interfaces, data ownership, security, privacy, dependencies, technology selection, migration, release policy, significant scope, or material risk. Routine reversible implementation details may be recorded in code review unless they affect a canonical contract or future compatibility.

## 3. Required decision record

Each record must include:
- unique stable `DEC-####` ID and concise title;
- lifecycle status and decision date;
- decision owner, required approver and actual approval record;
- context, problem statement and desired outcome;
- constraints, non-goals, assumptions and unknowns;
- options considered, including doing nothing where relevant;
- evidence, sources, experiments and confidence/limitations;
- selected option and explicit rationale;
- consequences, benefits, trade-offs and residual risks;
- affected specifications, features, modules, APIs, data and releases;
- security/privacy/safety and operational impact;
- implementation steps, migration and rollback/recovery plan;
- validation/test plan and success criteria;
- review trigger/date and superseding/superseded-by links;
- change/commit references when implementation occurs.

Unknown information must be labelled pending rather than fabricated.

## 4. Lifecycle

Allowed states:
- `PROPOSED`
- `UNDER_REVIEW`
- `ACCEPTED`
- `REJECTED`
- `SUPERSEDED`
- `WITHDRAWN`

Only the authorized owner/approver can accept a decision. Every transition records actor, timestamp, reason and supporting record. An accepted decision can later be superseded; its original history must remain readable.

## 5. Decision quality

A decision should state the problem rather than start with a preferred solution. Compare meaningful alternatives using relevant criteria such as user value, security, privacy, reliability, maintainability, compatibility, cost, complexity, reversibility, and evidence quality. Explain why the chosen option is preferable under the stated constraints and what would change the conclusion.

## 6. Evidence and assumptions

Separate measured results, authoritative requirements, expert judgement, estimates, and unverified assumptions. Link sources with dates and relevant locations. Record uncertainty and known evidence gaps. Do not present generated text, undocumented verbal claims, or a single unverified test as conclusive evidence.

## 7. Authority and approvals

The project constitution and user authority take precedence over lower-level decisions. Decisions cannot grant permission to bypass security controls, erase required audit history, or modify governing rules without the authorized process. High-impact, financial, destructive, external-control, privacy-sensitive, or production-impacting decisions require explicit authorized approval and risk review.

## 8. Implementation traceability

When a decision is implemented, link the relevant code/configuration changes, pull request or review, tests, release and rollback reference. Mark implementation separately from acceptance. If implementation diverges from the accepted decision, record a new decision or approved amendment rather than silently changing the original.

## 9. Review and reversal

Review a decision when its assumptions fail, dependencies change, security risk changes, acceptance criteria fail, cost/latency exceeds approved bounds, or a replacement becomes available. Reversal requires impact analysis, migration/rollback plan, and a new linked decision. Preserve the old decision as superseded, not deleted.

## 10. Conflicts and precedence

When decisions conflict:
1. identify the affected requirements and records;
2. compare authority, date, scope, evidence and explicit supersession;
3. apply the governing constitution and approved hierarchy;
4. escalate unresolved conflicts to the authorized owner;
5. record the resolution and update affected specifications/registries.

Do not infer precedence solely from which file was edited most recently.

## 11. Links to other registries

- Feature Registry: decisions that approve, reject, or change feature scope.
- Module Registry: ownership, boundaries and dependency decisions.
- API Registry: contract, versioning and compatibility decisions.
- Database Registry: source of truth, schema, retention and migration decisions.
- AI Registry: model/provider, permissions, evaluation and data-exposure decisions.
- Idea Vault: ideas promoted to formal consideration.
- Changelog/Version History: implemented and released changes.
- Project Progress: milestone impact and unresolved blockers.

Each linked record remains canonical in its owning registry.

## 12. Registry integrity checks

Detect duplicate IDs, missing approver for accepted decisions, missing rationale/options, unsupported evidence claims, unresolved conflicts, missing affected-record links, accepted decisions without review triggers when risk warrants them, and implemented/released claims without traceability. Ensure supersession links are reciprocal and IDs are never recycled.

## 13. Required verification tests

- IDs and lifecycle values are unique and valid.
- Acceptance is blocked when required approval or rationale is missing.
- Every accepted decision has context, options, evidence/assumptions and consequences.
- Material security/data/compatibility impact is recorded.
- Superseded decisions retain their history and links.
- Conflicts are flagged rather than silently overwritten.
- Implementation status requires code/test/release references.
- Access to sensitive decision records is permission-checked and audited.

## 14. Acceptance criteria for this specification

- The project owner approves the record schema, authority rules and lifecycle.
- Decision authority aligns with the Engineering Constitution and Security Rules.
- Registry links match the Feature, Module, API, Database, AI, Idea and Change registries.
- Approval and supersession workflows are testable.
- High-impact decisions require explicit evidence and approval.
- Unresolved policy choices are documented as pending decisions.

## 15. Current status and limitations

- Specification content: draft prepared for review.
- Registry implementation: NOT VERIFIED.
- Automated validation: NOT RUN.
- Existing decisions: must be inventoried from the canonical decision log and reviewed.
- Production: NOT VERIFIED.

This document does not claim that a decision-registry service or automated approval workflow is implemented.

## 16. BI-BUGS DECISION LOG BASELINE AND CURRENT RECORDS

`docs/DECISIONS/DECISION_LOG.md` is the current canonical record store for project decisions; this specification defines the registry schema and governance. Do not create duplicate records in a second file or treat a schema example as a real decision. Stable IDs remain unique and are never recycled.

| Decision ID | Title | Status | Evidence location | Scope boundary |
|---|---|---|---|---|
| DEC-BBE-001 | BI-BUGS Pest Control website is the primary project scope | ACCEPTED | ../DECISIONS/DECISION_LOG.md | Controls project purpose; detailed requirements remain open |
| DEC-BBE-002 | Build a new official BI-BUGS website from scratch | ACCEPTED | ../DECISIONS/DECISION_LOG.md | Approves new-build route only; not domain, hosting, content, workflow, payment, or production release |
| DEC-BBE-003 | India-wide and international geographic selector | ACCEPTED | ../DECISIONS/DECISION_LOG.md; WREQ-GEO-001 | Approves selector scope only; not nationwide or international service availability |
| DEC-BBE-004 | Initial owner-declared active areas and public contact channels | ACCEPTED — PARTIAL INPUT | ../DECISIONS/DECISION_LOG.md; Specification 31 Sections 22–24 | Owner-provided area/contact inputs only; not proof of per-service coverage; unresolved place-name wording is retained |
| DEC-BBE-005 | MP division/district and Rajasthan Dholpur selections | ACCEPTED | ../DECISIONS/DECISION_LOG.md; Specification 31 Section 23 | Location-selector selections only; not blanket service coverage |
| DEC-BBE-006 | Owner-provided Morena head-office address | ACCEPTED — ADDRESS TEXT ONLY | ../DECISIONS/DECISION_LOG.md; Specification 31 Section 24 | Address text captured; no verified coordinates/map pin |
| DEC-BBE-007 | Include an enquiry form in the first website release | ACCEPTED — FORM PRESENCE ONLY | ../DECISIONS/DECISION_LOG.md; WREQ-CJ-002 | Form presence only; exact fields, privacy, processing, staff handling and operation remain gated |
| DEC-BBE-008 | Exclude fertilizer / khad-bhandar premises and stock from pest-control services | ACCEPTED — OWNER-DIRECTED SERVICE EXCLUSION | ../DECISIONS/DECISION_LOG.md; Specification 32 OI-02 | Fertilizer shops/stores/godowns and fertilizer-stock treatments excluded; other warehouse/grain/food-storage candidates retained subject to individual approval |
| DEC-BBE-009 | Sole owner handles enquiries; official company email is sole destination | ACCEPTED — OWNER-DIRECTED AUTHORITY AND ROUTING | ../DECISIONS/DECISION_LOG.md; Specification 32 OI-06 | Only project owner may access/handle enquiries; designated destination is bibugspest24@gmail.com; privacy/security processing gates remain open |
| DEC-BBE-010 | Retain customer enquiries long-term; no automatic time-based deletion | ACCEPTED — OWNER-DIRECTED RETENTION PREFERENCE | ../DECISIONS/DECISION_LOG.md; Specification 32 OI-05 | Long-term retention preference; minimum-data, security, legal-rights, review/archive and secure deletion exceptions remain mandatory |
| DEC-BBE-011 | Minimal first-release sitemap: contact, address, previous work | ACCEPTED — OWNER-DIRECTED SITEMAP SCOPE | ../DECISIONS/DECISION_LOG.md; Specification 32 OI-07 | Three areas only; previous work requires genuine approved evidence |
| DEC-BBE-012 | Owner acceptance of conservative Release 1 defaults and deferral of unresolved detail | ACCEPTED — OWNER-DIRECTED RELEASE-1 BASELINE | ../DECISIONS/DECISION_LOG.md; Specification 32 Section 21; Specification 36 Section 8 | Eleven proposed defaults accepted as current baseline; unresolved privacy, data processing, assets, service claims, hosting, operations and release details remain deferred/gated |
| DEC-BBE-013 | Formal acceptance of BI-BUGS Documentation Phase 1 package | ACCEPTED — DOCUMENTATION PHASE 1 PACKAGE | ../DECISIONS/DECISION_LOG.md; Specification 36; Documentation Completion Matrix | Closes documentation deliverable only; no implementation, live data processing, purchase, hosting/DNS or production-release authority |
| DEC-BBE-014 | Approve first-release enquiry field inventory and responsive visual direction | ACCEPTED — FIELD INVENTORY AND DESIGN DIRECTION ONLY | ../DECISIONS/DECISION_LOG.md; Specification 31 WREQ-CJ-004 / WREQ-UX-001; Specification 32 | Six fields and modern/professional/mobile-first responsive direction only; no live personal-data processing, privacy approval or submission workflow |
| DEC-BBE-015 | Approve enquiry field requiredness | ACCEPTED — FIELD REQUIREDNESS ONLY | ../DECISIONS/DECISION_LOG.md; Specification 31 WREQ-CJ-005; Specification 32 Section 25; Specification 36 Section 14 | Name/Mobile/Pest-control problem required; Email/City-District/Message optional; no live processing or privacy/security approval |
| DEC-BBE-016 | Select Hindi and English for Release 1 website | ACCEPTED — OWNER-DIRECTED BILINGUAL LANGUAGE SCOPE | ../DECISIONS/DECISION_LOG.md; Specification 31 WREQ-UX-003; Specification 32 Section 33 | Hindi and English required for Contact, Address and Previous Work; exact copy, default language, switcher/navigation and legal text remain gated |
| DEC-BBE-017 | Approve amended Release 1 enquiry, location, customer-history, admin and security direction | ACCEPTED — OWNER-DIRECTED REQUIREMENTS WITH GATES | ../DECISIONS/DECISION_LOG.md; Specification 31 WREQ-CJ-006/WREQ-GEO-002/WREQ-ADM-001/WREQ-SEC-001; Specification 32 Section 34 | Owner-only Admin Panel and internal customer lookup; selectable problem options; cascading location and permission-based location autofill; full postal address/PIN; security architecture and privacy/data processing remain gated |


Seventeen owner decisions are recorded in the canonical decision log. DEC-BBE-004 is a partial-input decision; DEC-BBE-006 approves address text only; DEC-BBE-007 approves form presence only; DEC-BBE-008 excludes fertilizer/khad-bhandar premises and stock from the service catalogue. These limits are part of each decision and must not be broadened by implementation or summaries. This is a bounded repository inventory, not a claim that no verbal or external business decisions exist. Any additional owner decision must be captured in the canonical log with the complete schema before it is treated as binding.

**Review result:** Schema and all eighteen canonical decision-log entries are reconciled. Read-only registry validation is recorded in M-106. DEC-BBE-013 accepts the Documentation Phase 1 package; DEC-BBE-014 approves the field inventory and design direction; DEC-BBE-015 approves requiredness only; DEC-BBE-016 approves bilingual Hindi/English Release-1 language scope only. Neither authorizes live processing or production release.


**M-104 decision update:** DEC-BBE-012 records the owner acceptance of the eleven conservative Release-1 defaults and the explicit deferral boundaries. This is a disposition record, not implementation, legal approval, live enquiry-processing authorization or production release.

**M-105 decision update:** DEC-BBE-013 records the owner's explicit acceptance of the Documentation Phase 1 package. The acceptance closes the documentation deliverable only; implementation and production-release gates remain separate.

**M-106 historical update:** At that milestone, DEC-BBE-014 recorded the six field concepts (Email optional; other requiredness still awaiting a decision) and responsive design direction. DEC-BBE-015 subsequently approves requiredness. Personal-data processing, privacy wording, secure delivery and production release remain blocked pending separate review and verification.

| DEC-BBE-018 | Formal acceptance and closure of Phase 2 requirements baseline | ACCEPTED — PHASE 2 CLOSED | ../DECISIONS/DECISION_LOG.md; Specification 36 Section 32; M-131 | Accepts M-130 as basis for Phase 3 and closes requirements discovery; does not approve live processing, providers, purchases, hosting/DNS or production release |
| DEC-BBE-019 | Expand public website scope and premium immersive design direction | ACCEPTED — WEBSITE SCOPE / DESIGN DIRECTION | ../DECISIONS/DECISION_LOG.md; Specifications 17, 31, 32, 38 | Adds public Services experience and premium 3D/immersive design direction; only owner-verified services may be published; coding waits for complete documentation; no live processing or production authority |

**M-131 decision update:** DEC-BBE-018 records the owner's explicit acceptance of the complete M-130 requirements baseline. The canonical inventory now contains nineteen owner decisions, DEC-BBE-001–019. Phase 2 is formally CLOSED at 100%; all downstream legal/privacy, provider, source/licensing, runtime-security, hosting and production gates remain in force.

**M-135 decision update:** DEC-BBE-019 records the owner clarification that website coding is deferred, not website documentation/design planning. It expands the public website scope to include a Services experience and establishes a premium, accessible, mobile-first 3D/immersive visual direction. Per-service publication remains evidence- and owner-approval-gated.

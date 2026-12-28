# Decision Log

**Status:** Record template; decisions must be reviewed before acceptance.

Canonical policy: `../MASTER_SPECIFICATION/25_DECISION_REGISTRY.md`.

## Decision record template
- ID / title:
- Status: PROPOSED / UNDER_REVIEW / ACCEPTED / REJECTED / SUPERSEDED / WITHDRAWN
- Date / owner / approver:
- Context and constraints:
- Options considered:
- Evidence, assumptions, and uncertainty:
- Decision and rationale:
- Consequences, risks, and alternatives rejected:
- Related requirements, features, modules, commits, and tests:
- Reversal conditions / review date:

Accepted decisions should not be silently overwritten; supersede them with a linked decision. Do not include credentials or unnecessary personal data.

---

## DEC-BBE-001 — BI-BUGS Pest Control website is the primary project scope

- **Status:** ACCEPTED
- **Date:** 2026-11-17
- **Owner / approver:** Project Owner (explicit scope instruction)
- **Context and constraints:** Earlier project documents described BI-BUGS EMPIRE OS-X 2.0 inconsistently as a broad digital ecosystem or a platform for multiple field-service industries. The project owner clarified that BI-BUGS EMPIRE is being built for BI-BUGS Pest Control Services Pvt Ltd and its website; unrelated SAHIBEX work and generic enterprise scope must not be mixed into it.
- **Options considered:** (1) Continue with broad multi-industry platform scope; (2) make the BI-BUGS Pest Control Services website and its connected business workflows the primary and controlling scope.
- **Evidence, assumptions, and uncertainty:** The project owner's explicit instruction establishes the business purpose. Detailed website sitemap, approved service content, enquiry fields, booking rules, payment methods, and staff workflows still require requirements capture; they are not assumed by this decision.
- **Decision and rationale:** Option 2 is accepted. The public BI-BUGS Pest Control Services website is the primary customer-facing product. Backend, database, administration, communications, AI, automation, security, deployment, and reporting are supporting capabilities only where they serve the website and pest-control business workflows.
- **Consequences, risks, and alternatives rejected:** Generic multi-industry expansion, unrelated products, and speculative enterprise layers must not be treated as current delivery requirements. Existing architecture concepts are retained as future possibilities where appropriate; no historical material is deleted. Scope changes require a new owner-approved decision.
- **Related requirements, features, modules, commits, and tests:** `01_PROJECT_VISION.md`, `03_MASTER_BLUEPRINT.md`, `30_ROADMAP_20_YEARS.md`, `docs/MASTER_BLUEPRINT.md`, and the BI-BUGS website requirements to be specified.
- **Reversal conditions / review date:** Review only if the project owner explicitly changes the primary business purpose.


## DEC-BBE-002 — Build a new official BI-BUGS website from scratch

- **Status:** ACCEPTED
- **Date:** 2026-11-17
- **Owner / approver:** Project Owner (explicit instruction in the current ChatGPT conversation)
- **Context and constraints:** The project must establish its official BI-BUGS Pest Control Services website as a new build, rather than migrating, redesigning, or auditing an existing website as the source.
- **Options considered:** (1) Audit/migrate/redesign an existing official website; (2) build a new official BI-BUGS website from scratch.
- **Evidence, assumptions, and uncertainty:** Owner instruction: “BI-BUGS के लिए नई official website शुरू से बनानी है।” This confirms the new-build route only. It does not establish that no external website or business record exists, nor does it approve a domain, hosting provider, brand assets, service claims, sitemap, customer journey, payment/booking behavior, privacy terms, or production deployment.
- **Decision and rationale:** Option 2 is ACCEPTED. The official BI-BUGS website will be built from scratch. The owner-controlled source gate is recorded in `../MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md` and validated by `scripts/validate_website_source_gate.py`.
- **Consequences, risks, and alternatives rejected:** Do not treat an unverified external URL as the official source. Domain, DNS, hosting, content, integrations, and release remain separately gated. Preserve all existing repository history and files.
- **Related requirements, features, modules, commits, and tests:** `31_WEBSITE_REQUIREMENTS.md`, `32_WEBSITE_DISCOVERY_WORKBOOK.md`, `scripts/validate_website_source_gate.py`, `testing/test_validate_website_source_gate.py`.
- **Reversal conditions / review date:** Change only through a new explicit owner-approved decision that supersedes this record.


## DEC-BBE-003 — India-wide and international geographic selector

- **Status:** ACCEPTED
- **Date:** 2026-11-23
- **Owner / approver:** Project Owner (explicit instruction in current conversation)
- **Context and constraints:** The new BI-BUGS website needs a location-selection scope that is not restricted to the company's currently confirmed service areas.
- **Decision:** Provide a distinct India selector covering all States/Union Territories and cities, plus a separate `International / World` option with country selection.
- **Evidence / approval boundary:** Owner instruction: “All India sabhi rajy or sabhi Sahar or ek agal se world ke desh ka option bhi rajhnA.” This approves the geographic selection scope only. It does not confirm service availability in all Indian locations or any overseas country.
- **Consequences / controls:** Requested/customer-selected location must remain distinct from confirmed service coverage. Never claim availability unless the relevant service has owner-confirmed coverage and has passed its evidence, compliance/safety, owner-approval and public-content publication gates. Enquiry-form use remains subject to customer-journey and privacy approval.
- **Related requirements:** `WREQ-GEO-001` in `../MASTER_SPECIFICATION/31_WEBSITE_REQUIREMENTS.md`; OI-03 in `../MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md`.
- **Reversal conditions:** Change only through a subsequent explicit owner-approved decision.


### Standardized decision record fields (M-091)

- **Context and constraints:** The owner wanted the website location selector to support broad geographic discovery while keeping actual BI-BUGS service availability separate.
- **Options considered:** (1) Limit selector choices to the currently owner-declared areas; (2) provide an India-wide State/UT and city selector plus a separate International/World country option, while keeping unverified areas inactive for service claims.
- **Evidence, assumptions, and uncertainty:** Owner instruction recorded in this decision. The location catalogue is reference data only; populated-place records are not official municipal boundaries and do not prove service coverage.
- **Decision and rationale:** Option 2 is accepted as selector scope. It supports location discovery without asserting that services are available everywhere.
- **Consequences, risks, and alternatives rejected:** Every service/area pair remains subject to its own evidence and approval. Do not label selector availability as service availability.
- **Related requirements, features, modules, commits, and tests:** WREQ-GEO-001; Specification 31 Section 21; Specification 32 OI-03; location catalogue governance Specification 35. No feature/module implementation is claimed.
- **Reversal conditions / review date:** Revisit only on explicit owner instruction or if the geographic selector requirement changes.


## DEC-BBE-004 — Initial owner-declared active areas and public contact channels

- **Status:** ACCEPTED — PARTIAL GEOGRAPHIC/CONTACT INPUT
- **Date:** 2026-11-23
- **Owner / approver:** Project Owner (explicit instruction in current conversation)
- **Decision / supplied inputs:** Owner-declared active areas: Madhya Pradesh — Chambal region, Gwalior, Bhopal, Indore; Rajasthan — Jaipur, Jaisalmer; Uttar Pradesh — Agra. Owner supplied `Sambhav` as an additional Madhya Pradesh name and `Bolpur` as an additional Rajasthan name; both are retained verbatim pending clarification. Other India locations and all international countries remain inactive for now, while remaining available in the geographic selector.
- **Head office:** Morena, Madhya Pradesh (city only; exact address/landmark/map pin pending).
- **Public contact channels:** `7049967806`, `7869120139`, `bibugspest24@gmail.com`. Owner supplied these for website contact display. This does not approve WhatsApp integration or emergency/business-hour promises.
- **Evidence / boundary:** These are owner-provided website area declarations, not independent proof of every service's availability. Each service must still pass its own evidence, coverage, safety/compliance, owner approval and public-content gate. Chambal boundary is not yet defined.
- **Related records:** OI-03 in `../MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md`; Specification 31 Section 22.
- **Reversal / update:** Owner may later activate additional locations or revise this list through an explicit instruction.


### Standardized decision record fields (M-091)

- **Context and constraints:** The website needs owner-supplied initial location/contact inputs, but the selector list must not be mistaken for a verified service-coverage map.
- **Options considered:** (1) Infer broad service availability from the selected areas; (2) record the owner-declared areas and contact channels as selector/content inputs only, with service-level availability separately gated.
- **Evidence, assumptions, and uncertainty:** Evidence is the owner's supplied area/contact text recorded in this decision and Specification 31. The extra place-name strings Sambhav and Bolpur remain verbatim unresolved inputs; no map pin, hours or emergency policy is inferred.
- **Decision and rationale:** Option 2 is accepted. Preserve owner-provided inputs and their limits without converting them into unsupported service claims.
- **Consequences, risks, and alternatives rejected:** Do not publish blanket service coverage. Per-service capability, district coverage, safety/compliance and public wording require separate evidence and approval.
- **Related requirements, features, modules, commits, and tests:** OI-03; Specification 31 Sections 22–24; Specification 32 Section 5; DEC-BBE-005 and DEC-BBE-006. No implementation is claimed.
- **Reversal conditions / review date:** Revise only through an explicit owner instruction; clarify unresolved place-name strings before publishing them.


## DEC-BBE-005 — Madhya Pradesh division/district and Rajasthan Dholpur selections

- **Status:** ACCEPTED — OWNER GEOGRAPHIC SELECTION INPUT
- **Date:** 2026-11-23
- **Owner / approver:** Project Owner (explicit instruction in current conversation)
- **Decision:** Select the Madhya Pradesh divisions Chambal, Gwalior, Bhopal and Indore and every district within each division. Selected MP districts: Chambal — Morena, Bhind, Sheopur; Gwalior — Gwalior, Shivpuri, Guna, Ashoknagar, Datia; Bhopal — Bhopal, Sehore, Raisen, Rajgarh, Vidisha; Indore — Indore, Dhar, Jhabua, Alirajpur, Barwani, Khargone, Khandwa, Burhanpur. Also select Dholpur district in Rajasthan. Prior owner-selected Jaipur, Jaisalmer and Agra remain active.
- **Evidence:** MP district portal and MP Gazette dated 21 August 2026, Schedule II, support the division/district grouping; Rajasthan Government 2026–27 district listing includes Dholpur.
- **Boundary:** Selection applies to the location selector/active-area register only. It does not certify every service's coverage in every district. Per-service evidence, coverage, safety/compliance, owner and public-content approvals remain required.
- **Related records:** Specification 31 Section 23; Specification 32 OI-03 and Section 5.
- **Reversal / update:** Change only through a subsequent explicit owner-approved instruction.


### Standardized decision record fields (M-091)

- **Context and constraints:** The owner specified initial selector districts by MP division and requested Dholpur in Rajasthan. The selection is not a statement that every pest-control service is operational in each district.
- **Options considered:** (1) Select the requested districts for the location experience only; (2) treat every selected district as blanket coverage for every service.
- **Evidence, assumptions, and uncertainty:** Owner selection is recorded in this decision. The division/district grouping evidence cited above supports the administrative grouping; it does not verify BI-BUGS operational service capacity.
- **Decision and rationale:** Option 1 is accepted. Record the requested districts as selector/owner-area inputs while preserving per-service publication gates.
- **Consequences, risks, and alternatives rejected:** Do not claim service availability from selector activation. Service-by-service coverage evidence and owner approval remain mandatory.
- **Related requirements, features, modules, commits, and tests:** Specification 31 Section 23; Specification 32 OI-03 and Section 5; LOCATION_AREA_REGISTER.json and its strict validator. This is not a live selector implementation.
- **Reversal conditions / review date:** Change only through a subsequent explicit owner-approved instruction.


## DEC-BBE-006 — Owner-provided Morena head-office address

- **Status:** ACCEPTED — ADDRESS TEXT CAPTURED
- **Date:** 2026-11-23
- **Owner / approver:** Project Owner (explicit address supplied in current conversation)
- **Address text:** Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001.
- **Use:** BI-BUGS head-office address for website requirements/content planning.
- **Evidence / limits:** Owner-supplied text; spelling of locality terms is retained as provided. No map pin, latitude/longitude, building/plot number or geocoding verification supplied. Do not fabricate coordinates or map links.
- **Related records:** Specification 31 Section 24; Specification 32 OI-03 and Section 5.
- **Reversal / update:** Revise only through a subsequent explicit owner-approved instruction.


### Standardized decision record fields (M-091)

- **Context and constraints:** The website needs a source-backed head-office postal address. The owner supplied text but no verified coordinates or map pin.
- **Options considered:** (1) Publish only the supplied postal address text; (2) infer a map pin, latitude/longitude or additional street/plot details.
- **Evidence, assumptions, and uncertainty:** The address string is owner-supplied. No geocoding or independent verification is recorded; spelling is retained as provided.
- **Decision and rationale:** Option 1 is accepted for requirements/content planning. No inferred location detail is added.
- **Consequences, risks, and alternatives rejected:** Do not create a map link or precise location pin without owner confirmation and independent verification.
- **Related requirements, features, modules, commits, and tests:** Specification 31 Section 24; Specification 32 OI-03 and Section 5. No map feature or geocoding integration is approved.
- **Reversal conditions / review date:** Update only after explicit owner confirmation of revised address text or coordinates.


## DEC-BBE-007 — Include a website enquiry form in first release

- **Status:** ACCEPTED — CUSTOMER-ACTION SCOPE ONLY
- **Date:** 2026-12-26
- **Owner / approver:** Project Owner (explicit instruction in current ChatGPT conversation: “Enquiry form bhi hona chahiye”).
- **Context and constraints:** The first official BI-BUGS website release already has owner-provided public phone and email contact channels. The owner has now explicitly selected an enquiry form as an additional customer contact path.
- **Options considered:** (1) Phone/email links only; (2) phone/email links plus a website enquiry form.
- **Decision and rationale:** Option 2 is ACCEPTED. The first website release shall include an enquiry form in addition to the owner-provided phone and email contact channels.
- **Approval boundary:** This decision approves the presence of an enquiry form only. It does not approve exact field names/requiredness, collection of phone/email/address/location/photos, service selection, preferred appointment/callback date, file uploads, consent wording, privacy notice, retention/deletion, storage provider/database, notification recipient, staff roles, assignment/status workflow, response-time promise, spam controls, analytics, WhatsApp, appointment booking, online payment, or customer accounts. Those remain open under OI-05/OI-06 and related gates. Do not collect or transmit personal data until the minimum data schema, purpose, privacy/consent, retention, security, recipient and handling workflow are approved.
- **Consequences and risks:** Form UI and processing are not implementation-authorized by this decision alone. The form must not be represented as operational until secure submission, validation, abuse protection, storage/delivery, authorized access, deletion/retention, acknowledgement and failure handling are implemented and tested. Do not promise a callback or response time unless separately approved.
- **Related records:** Specification 31 `WREQ-CJ-002`; Specification 32 OI-04, OI-05 and OI-06; `docs/MASTER_SPECIFICATION/34_CROSS_DOCUMENT_TRACEABILITY_AUDIT.md`.
- **Reversal conditions / review date:** Change only through a subsequent explicit owner-approved decision.

### Standardized decision record fields (M-091)

- **Evidence, assumptions, and uncertainty:** The source is the owner's explicit instruction to include an enquiry form. It establishes form presence only; it does not authorize collecting, transmitting or storing personal data.
- **Consequences, risks, and alternatives rejected:** A visible form without an approved secure processing path could expose customer information or silently lose enquiries. The UI and processing must remain non-operational for real customer data until privacy, security, recipient, retention, validation, failure handling and release checks pass. No response-time promise is authorized.
- **Related requirements, features, modules, commits, and tests:** WREQ-CJ-002; Specification 31 Section 25; Specification 32 OI-04/OI-05/OI-06; Specifications 15, 18 and 29; DEC-BBE-007 scope audit in Specification 34. No form implementation is claimed.


## DEC-BBE-008 — Exclude fertilizer / khad-bhandar premises and stock from pest-control services

- **Status:** ACCEPTED — OWNER-DIRECTED SERVICE EXCLUSION
- **Date:** 2026-12-27
- **Owner / approver:** Project Owner (explicit instruction in the current conversation: “khad bhandar wala pura hata dena or baki sab dal dena”).
- **Context and constraints:** The broad BI-BUGS discovery catalogue contains generic warehouse/godown, stored-product and commodity categories. These could otherwise be misread as including fertilizer shops, fertilizer stores (khad bhandars), fertilizer godowns or fertilizer-stock treatment.
- **Options considered:** (1) Leave fertilizer premises/stock implicitly covered by generic warehouse wording; (2) explicitly exclude fertilizer/khad-bhandar premises and fertilizer stock while retaining unrelated eligible warehouse, grain and food-storage pest-control candidates.
- **Evidence, assumptions, and uncertainty:** The owner's instruction expressly excludes “khad bhandar” work and asks to retain the remaining services. “Khad bhandar” is recorded as fertilizer shop/store/godown; no wider exclusion of all warehouses, grain storage or food commodities is inferred.
- **Decision and rationale:** Option 2 is ACCEPTED. Exclude fertilizer shops/stores/khad bhandars, fertilizer godowns, fertilizer-stock/commodity pest treatment, inspection and fumigation from BI-BUGS service scope. Explicitly state this exclusion in generic warehouse and commodity entries so they cannot imply fertilizer work. Retain the other candidate services, subject to their individual capability, evidence, coverage, safety/compliance and publication gates.
- **Consequences, risks, and alternatives rejected:** No fertilizer-store service may be listed, advertised, inferred from generic warehouse services or published. Do not remove unrelated warehouse/godown, stored-grain, food-commodity or pipeline services. This decision does not approve the remaining 113 candidates as services BI-BUGS actually delivers.
- **Related requirements, features, modules, commits, and tests:** Specification 31 Section 19; Specification 32 OI-02, Sections 4.5, 4.6 and 4.11; `scripts/validate_service_catalogue.py`; `testing/test_validate_service_catalogue.py`. No product implementation is claimed.
- **Reversal conditions / review date:** Change only through a subsequent explicit owner-approved decision.


## DEC-BBE-009 — Sole-owner enquiry responsibility and company email destination

- **Status:** ACCEPTED — OWNER-DIRECTED AUTHORITY AND ROUTING
- **Date:** 2026-12-27
- **Owner / approver:** Project Owner (explicit instruction in the current conversation).
- **Options considered:** (1) Allow multiple staff recipients/handlers; (2) restrict all enquiry authority to the sole owner/founder and use one company email destination.
- **Evidence, assumptions, and uncertainty:** Explicit owner instruction in the current conversation confirms sole ownership/founder authority and names `bibugspest24@gmail.com`. No personal email address or staff identity is supplied.
- **Decision and rationale:** Option 2 is ACCEPTED. The project owner is the sole owner and founder and the only person authorized to receive, view, and handle website enquiries. The official company email `bibugspest24@gmail.com` is the sole designated enquiry destination. No other staff member, role, shared mailbox, or external recipient is authorized unless the owner explicitly changes this decision.
- **Context and constraints:** The first website release includes an enquiry form under DEC-BBE-007. This decision resolves who owns enquiry responsibility and names the official company email destination; it does not approve a third-party email provider integration, mail credentials, database, public form fields, privacy notice, consent wording, retention/deletion period, security controls, or production transmission.
- **Evidence:** Owner instruction: “sirf aur sirf mere me hu owner founder sirf me hi or ye company ke gmail par bibugspest24@gmail.com”.
- **Consequences, risks, and alternatives rejected:** Do not create staff accounts, staff assignment, multi-user enquiry access, or alternate recipients. The company email is the sole designated destination. Personal-data collection/transmission remains blocked until OI-05 privacy/data requirements and secure delivery, access, retention, deletion, abuse protection, and failure handling are approved and verified. Do not invent the owner's personal email address or name.
- **Related requirements, features, modules, commits, and tests:** DEC-BBE-007; Specification 31 WREQ-CJ-002; Specification 32 OI-05/OI-06; enquiry security and release requirements. No form implementation is claimed.
- **Reversal conditions / review date:** Change only on explicit instruction from the project owner.


## DEC-BBE-010 — Long-term retention of customer enquiries

- **Status:** ACCEPTED — OWNER-DIRECTED LONG-TERM RETENTION PREFERENCE
- **Options considered:** (1) Automatic deletion after a fixed period; (2) retain enquiry records long-term without automatic time-based deletion, subject to legal, customer-rights, minimization and security safeguards.
- **Date:** 2026-12-27
- **Owner / approver:** Project Owner (explicit instruction in the current conversation).
- **Evidence, assumptions, and uncertainty:** Owner instruction: customer relationships should be maintained over the long term and enquiry records should not be automatically removed; the user stated they should always remain saved.
- **Decision and rationale:** Do not apply automatic time-based deletion to customer enquiry records. Retain records long-term to support continuity of customer relationships and follow-up. Preserve enquiry history and relevant customer interactions under the sole-owner access rule in DEC-BBE-009.
- **Important limits:** “Long-term” does not authorize insecure or unlimited collection, public exposure, indefinite retention of unnecessary sensitive data, or overriding applicable law and valid customer rights. Collect only approved minimum fields; protect records with access controls, encryption where supported, audit logs, backups and recovery controls. Establish a documented review/archive process and a secure process for correction, export, restriction or deletion when legally required or validly requested. Backups and copies must follow the approved lifecycle. Do not claim legal compliance without jurisdiction-specific review.
- **Context and constraints:** This decision records the owner’s retention preference, not approval of all enquiry fields, privacy notice, lawful basis, consent wording, storage provider, backup duration, technical implementation or production data collection. Real customer data remains blocked until these controls and secure processing are designed, reviewed and tested.
- **Consequences, risks, and alternatives rejected:** No automatic expiry job or fixed-age purge may remove enquiry history. Do not interpret this as permission to retain unnecessary sensitive data or disregard lawful requests/obligations. Apply least privilege, encryption where supported, auditability, backup lifecycle and periodic necessity review.
- **Related requirements, features, modules, commits, and tests:** DEC-BBE-007, DEC-BBE-009; DEC-BBE-010; Specification 31 WREQ-CJ-002; Specification 32 OI-05/OI-06; security, privacy, database and release requirements. No storage or retention implementation is claimed.
- **Reversal conditions / review date:** Change only on explicit instruction from the project owner, subject to applicable legal requirements.
- **Related records:** DEC-BBE-007, DEC-BBE-009; Specification 31 WREQ-CJ-002; Specification 32 OI-05/OI-06; Security and Database specifications.
- **Reversal conditions:** Change only on explicit instruction from the project owner, subject to applicable legal requirements.


## DEC-BBE-011 — Minimal first-release website scope: contact, address and previous-work record

- **Status:** ACCEPTED — OWNER-DIRECTED SITEMAP SCOPE
- **Options considered:** (1) Multi-page marketing/service site; (2) limited release with contact, address and previous-work record.
- **Date:** 2026-12-27
- **Owner / approver:** Project Owner.
- **Evidence, assumptions, and uncertainty:** Owner instruction: only contact, address and previous work record. The previously approved enquiry-form presence remains part of Contact; data processing remains gated by OI-05.
- **Decision and rationale:** Option 2 accepted. Do not add separate Home, About, service catalogue, service-area, FAQ, industry or staff pages unless the owner changes scope.
- **Context and constraints:** This decision narrows the public content scope only; DEC-BBE-007 enquiry form presence remains part of Contact and privacy/security gates still apply. No portfolio content is authorized without evidence and publication permission.
- **Consequences, risks, and alternatives rejected:** Previous-work entries must be genuine, supported by owner-provided evidence and approved for publication. Never invent clients, jobs, dates, locations, photos, outcomes or testimonials. Do not publish identifying customer material without permission.
- **Related requirements, features, modules, commits, and tests:** DEC-BBE-002, DEC-BBE-007; Specification 32 OI-07. Scope decision only; no implementation claimed.
- **Reversal conditions / review date:** Change only on explicit owner instruction.


## DEC-BBE-012 — Owner acceptance of conservative Release 1 defaults and deferral of unresolved detail

- **Status:** ACCEPTED — OWNER-DIRECTED RELEASE-1 BASELINE / REMAINING DETAIL DEFERRED
- **Date:** 2026-12-27
- **Owner / approver:** Project Owner (explicit response in the current ChatGPT conversation: “Pahle ise dalo bad me jab lagega ham update kar dege abhi ye pura karo”; this accepts the eleven conservative defaults presented immediately before the response).
- **Context and constraints:** Documentation Phase 1 was waiting for a consolidated owner disposition of OI-01–OI-11. The owner instructed that the proposed baseline be entered now and revised later when needed. This decision records the exact conservative Release-1 defaults and defers unresolved details; it does not fabricate business facts or grant implementation, personal-data processing, purchasing, DNS, hosting or production-release authority.
- **Options considered:** (1) Leave all eleven proposal groups undecided and block documentation reconciliation; (2) accept the conservative, limited Release-1 defaults now, explicitly defer unresolved details and preserve separate privacy/security/implementation/release gates.
- **Evidence, assumptions, and uncertainty:** The owner's current instruction accepts the eleven proposals in the immediately preceding assistant message as the initial baseline, with future updates permitted. Existing owner facts and decisions DEC-BBE-001–011 remain authoritative. This is not approval of any unstated field, claim, asset, supplier, budget, processor, legal conclusion or production action.
- **Decision and rationale:** Option 2 is ACCEPTED with the following exact boundaries:
  1. Public identity: display `BI-BUGS Pest Control Services Pvt Ltd` as plain text only; no invented logo, certification, badge, guarantee, statistic or brand claim.
  2. Services: no public Services page or unverified service-availability claims in Release 1; retain the 113-candidate catalogue as internal/future reference; DEC-BBE-008 fertilizer/khad-bhandar exclusion remains absolute.
  3. Contact: show only owner-supplied phone numbers `7049967806`, `7869120139` and official email `bibugspest24@gmail.com`.
  4. Address: show only the owner-supplied text `Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001`; do not infer map pin, coordinates, opening hours or coverage.
  5. Enquiry form: include form presence under DEC-BBE-007, but do not collect or transmit live customer personal data until approved privacy/data requirements and secure processing are designed, reviewed and tested.
  6. Enquiry authority: the owner remains the sole handler; `bibugspest24@gmail.com` remains the sole designated destination under DEC-BBE-009; no staff or alternate recipients.
  7. Previous Work: publish only genuine completed-work evidence with owner-confirmed publication permission; otherwise leave the section empty or withheld.
  8. Design/accessibility: use responsive mobile-first structure, semantic HTML, keyboard operability, visible focus, labelled controls and readable contrast; WCAG 2.2 AA is an acceptance target, not a compliance claim. No unapproved brand assets or assumed launch language.
  9. Technical/hosting: prefer static-first, minimal-dependency architecture where suitable and require HTTPS; no domain/hosting purchase, DNS change, external processor or production customer-data storage without separate approval.
  10. Operations/release: owner remains the business decision authority; before launch require documented and tested monitoring, incident route, backup/recovery and rollback controls.
  11. Acceptance: use the measurable Release-1 criteria recorded in Specification 36; package acceptance and production release remain distinct explicit gates.
- **Deferrals and approval boundaries:** Exact logo/brand assets/visual tokens; detailed service capability, delivery model and public claims; operating hours/emergency policy; exact form fields, privacy notice, lawful basis, consent and data-flow; secure email/submission implementation; portfolio evidence and permissions; launch languages and final visual design; domain, DNS, hosting provider, budget and data region; named operational contacts, monitoring/backup/incident/rollback implementation; and production release are deferred until their relevant later phase. No personal-data collection/transmission, service claim, portfolio publication, purchase, DNS change, hosting commitment or public launch is authorized by this decision. Dataset-specific licence/crosswalk work remains deferred with the future location selector.
- **Consequences, risks, and alternatives rejected:** The three-area sitemap in DEC-BBE-011 remains controlling. Enquiry form presence is not live processing. The supplied contact/address text does not imply opening hours, emergency response or service coverage. The empty/withheld portfolio state is valid. The owner may update any baseline item later through a new dated decision or superseding amendment; history must be preserved. Documentation may now reconcile all eleven owner-input groups as explicitly dispositioned, while deferred details remain visible as future gates.
- **Related requirements, features, modules, commits, and tests:** DEC-BBE-007–011; WREQ-CJ-002 and WREQ-WEB-001; Specifications 31, 32, 34, 36; decision registry and website requirement traceability validators. Documentation/governance decision only; no product implementation is claimed.
- **Reversal conditions / review date:** Owner may revise this baseline at any time through an explicit subsequent instruction; privacy, security, legal, purchasing and production controls remain mandatory regardless of revision.


## DEC-BBE-013 — Formal acceptance of BI-BUGS Documentation Phase 1 package

- **Status:** ACCEPTED — DOCUMENTATION PHASE 1 PACKAGE
- **Date:** 2026-12-27
- **Owner / approver:** Project Owner (explicit response in the current ChatGPT conversation: “Ha”, directly answering whether the current Documentation Phase 1 package is formally accepted).
- **Context and constraints:** The owner approval packet, conservative Release-1 baseline DEC-BBE-012, documented requirements, cross-document reconciliation and verification evidence were presented for final package acceptance. The owner explicitly accepted the package.
- **Options considered:** (1) Leave Documentation Phase 1 pending; (2) accept the complete documented Phase 1 package with all recorded boundaries and deferred gates preserved.
- **Evidence, assumptions, and uncertainty:** The owner's affirmative response accepts the current documented Phase 1 package as presented, including its stated boundaries, deferred detail and separate production-release gates. Repository verification evidence is recorded in M-105.
- **Decision and rationale:** Option 2 is ACCEPTED. Documentation Phase 1 is formally ACCEPTED and CLOSED at 100% for the documentation deliverable. The accepted baseline is DEC-BBE-001–013, including DEC-BBE-012. The acceptance is limited to the documentation package and the scope/evidence recorded in the repository.
- **Consequences, risks, and alternatives rejected:** This acceptance does not mean the website or any product feature is implemented, tested end-to-end, hosted or released. It does not authorize live personal-data collection/transmission, third-party processors, service availability claims, portfolio publication without evidence/permission, purchases, DNS changes, hosting commitments, or production deployment. All deferred requirements and security/privacy/legal/operational gates remain mandatory before their affected work or release.
- **Related requirements, features, modules, commits, and tests:** DEC-BBE-001–012; Specifications 25, 31, 32, 34, 36; M-105 progress and verification records; `testing/test_documentation_phase1_acceptance.py`.
- **Reversal conditions / review date:** Owner may amend the baseline through a subsequent dated decision; preserve this acceptance and its history.
- **Next phase gate:** Requirements & Business Discovery may begin using the accepted baseline. Product coding remains prohibited until its applicable detailed requirements and architecture/security gates are approved; production release requires separate explicit approval.




## DEC-BBE-014 — Approve first-release enquiry field inventory and responsive visual direction

- **Status:** ACCEPTED — FIELD INVENTORY AND DESIGN DIRECTION ONLY
- **Date:** 2026-12-27
- **Owner / approver:** Project Owner (explicit confirmation: “Sab sahi h kam ko age pura karo”, responding to the six-field enquiry-form proposal and modern, professional, mobile-first responsive design recommendation).
- **Context and constraints:** DEC-BBE-007 approves form presence but not field schema. The owner was shown six proposed fields and a design direction. Acceptance does not authorize live personal-data processing.
- **Options considered:** (1) Keep field inventory unresolved; (2) approve the proposed six fields while preserving privacy/security gates. For design: (a) leave direction unspecified; (b) use a modern, professional, mobile-first responsive direction without inventing brand assets.
- **Evidence, assumptions, and uncertainty:** Owner confirmation “Sab sahi h” followed the explicit proposal: Name; Mobile number; Email (optional); City/District; Pest-control problem; Message; plus modern, professional, mobile-first responsive design. Requiredness for fields other than optional Email, validation details, purpose/lawful basis, privacy notice, consent, processors, storage/delivery/security controls and final copy remain unresolved.
- **Decision and rationale:** Option 2 and design option (b) are ACCEPTED. The Release-1 form field concepts are Name, Mobile number, Email address (optional), City/District, Pest-control problem and Message. Email is optional; do not infer requiredness for the other five fields. Use a modern, professional, mobile-first responsive design. Preserve semantic HTML, labelled controls, keyboard operation, visible focus, readable contrast and WCAG 2.2 AA as a target under DEC-BBE-012.
- **Consequences, risks, and alternatives rejected:** Do not add address, photos/uploads, property type, appointment date, payment, account, WhatsApp, tracking or other fields/features without a new owner decision. This approval does not authorize collecting, transmitting, storing or emailing real customer data. Before live processing, separately approve and verify purpose/lawful basis, privacy notice/consent, minimization, validation/abuse controls, secure storage/delivery, encryption/access controls, auditability, backup/recovery, rights handling, error/failure behavior and end-to-end tests. DEC-BBE-009 remains controlling: only the owner handles enquiries and `bibugspest24@gmail.com` is the sole designated destination. DEC-BBE-010 remains controlling for long-term retention subject to law, customer rights and safeguards.
- **Related requirements, features, modules, commits, and tests:** WREQ-CJ-004 and WREQ-UX-001 in Specification 31; Specification 32 OI-04/OI-05/OI-06/OI-08; DEC-BBE-007, DEC-BBE-009, DEC-BBE-010 and DEC-BBE-012; enquiry-field requirement regression tests. No live form processing or product implementation is claimed.
- **Reversal conditions / review date:** Change only through a subsequent explicit owner-approved decision. Re-review before implementation if privacy/security review shows a field is unnecessary or unsafe.
- **Subsequent decision note:** DEC-BBE-015 later approves the requiredness matrix only. The original six-field inventory, exclusions and no-live-processing boundary remain unchanged.


## DEC-BBE-015 — Approve enquiry field requiredness

- **Status:** ACCEPTED — FIELD REQUIREDNESS ONLY
- **Date:** 2026-12-27
- **Owner / approver:** Project Owner (explicit “Ha” in response to M-109 approval question).
- **Context and constraints:** DEC-BBE-014 approved six field concepts but left five requiredness choices unspecified.
- **Options considered:** Leave requiredness open, or accept the proposed matrix while retaining privacy/security gates.
- **Evidence, assumptions, and uncertainty:** The owner's “Ha” directly approves: Name required; Mobile number required; Email optional; City/District optional; Pest-control problem required; Message optional. It does not approve exact lengths, phone formats, lawful basis, notice/consent, processor, storage, delivery or live processing.
- **Decision and rationale:** The six-field inventory is unchanged. Name, Mobile number and Pest-control problem are REQUIRED. Email, City/District and Message are OPTIONAL.
- **Consequences, risks, and alternatives rejected:** Requiredness approval only. No live collection, transmission, storage, email integration or production operation. WREQ-DATA-001 gates remain mandatory. No extra fields, OTP, SMS, WhatsApp, attachments, third-party CAPTCHA, analytics or tracking. DEC-BBE-009 remains controlling: sole owner handler and bibugspest24@gmail.com sole destination.
- **Related requirements, features, modules, commits, and tests:** WREQ-CJ-004/WREQ-CJ-005; Specifications 31, 32 and 36; decision registry and traceability tests. No product implementation claimed.
- **Reversal conditions / review date:** Change only through a subsequent explicit owner-approved decision; review detailed validation before implementation.


## DEC-BBE-016 — Select Hindi and English for Release 1 website

- **Status:** ACCEPTED — OWNER-DIRECTED BILINGUAL LANGUAGE SCOPE
- **Date:** 2026-12-28
- **Owner / approver:** Project Owner (explicit instruction: “BI-BUGS Release 1 website language decision: हिंदी और English दोनों. इसे owner decision के रूप में दर्ज करके आगे Phase 2 का काम पूरा करो।”)
- **Context and constraints:** M-114 prepared separate English and Hindi draft copy for the three approved Release-1 areas (Contact, Address and Previous Work). M-117 identified launch-language selection as an open Phase 2 owner input. The owner has now explicitly selected both Hindi and English.
- **Options considered:** Hindi only; English only; both Hindi and English.
- **Evidence, assumptions, and uncertainty:** The owner's explicit current instruction selects both languages. This approves bilingual Release-1 language scope; it does not approve every sentence of either draft, translation quality, final headings/CTA, layout/navigation, language-switcher behavior, accessibility testing or publication.
- **Decision and rationale:** Release 1 shall support both Hindi and English for the approved Contact, Address and Previous Work areas. Both languages must convey equivalent, factually consistent information. The owner-supplied business identity, phone numbers, email and address must remain accurate in both versions. Do not add unapproved services, availability claims, hours, guarantees, pricing, testimonials, map pins or additional pages.
- **Consequences, risks, and alternatives rejected:** A single-language-only Release 1 is not the selected scope. Both language variants require editorial review before publication. Do not infer a particular default language, language-switcher design, URL structure or translation of legal/privacy text from this decision. Privacy/legal wording remains subject to qualified review and explicit approval. The enquiry form remains non-operational for real personal data until WREQ-DATA-001 and security gates pass.
- **Related requirements, features, modules, commits, and tests:** Specification 31 WREQ-UX-002 and WREQ-ID-001/WREQ-CNT-001/WREQ-ADDR-001/WREQ-WORK-001; Specification 32 Sections 29 and 32; Specification 36 Sections 16 and 19; DEC-BBE-011, -012 and -014; bilingual copy and decision-registry regression tests.
- **Reversal conditions / review date:** Change only through a subsequent explicit owner-approved decision; preserve this decision and its history.
- **Explicit non-approval:** No exact copy, translation, default language, switcher behavior, navigation model, layout, privacy notice, legal basis or production release is approved by language selection alone.

## DEC-BBE-017 — Owner-approved Release 1 enquiry, location, customer-history and admin direction

- **Status:** ACCEPTED — OWNER-DIRECTED REQUIREMENTS WITH IMPLEMENTATION AND PRIVACY GATES
- **Date:** 2026-12-28
- **Owner / approver:** Project Owner (explicit 21-item response: YES/NO/CHANGE decisions).
- **Context:** The owner reviewed the Release 1 enquiry validation and acceptance checklist. The owner accepted items 1, 2, 3, 6, 7, 9, 11, 12, 13, 15, 16, 18, 20 and 21; and supplied revised direction for items 4, 5, 8, 10, 14, 17 and 19. This decision records only the scope actually stated and does not infer unspecified technical, legal or provider choices.
- **Context and constraints:** The owner reviewed a 21-item YES/NO/CHANGE approval list and explicitly accepted or revised each item as recorded below. The earlier Release 1 defaults remain in force except where this decision explicitly supersedes them. The owner is the sole administrator under DEC-BBE-009.
- **Options considered:** Retain earlier minimal public-only scope; or amend it with the owner-directed selectable enquiry, locality hierarchy/location assistance, internal customer lookup and owner-only Admin Panel while retaining privacy/security gates. The owner selected the amended direction.
- **Evidence, assumptions, and uncertainty:** Evidence is the owner's explicit response dated 2026-12-28. The owner approved capability direction and named field rules, not a map provider, exact map coordinates, locality-source coverage, customer-record source/schema, lawful basis, privacy notice, hosting or authentication implementation. No credentials or customer data were supplied.
- **Decision and rationale:** Adopt the field rules and capabilities described in this decision. Keep public information areas Contact, Address and Previous Work, bilingual Hindi/English. Add an internal owner-only Admin Panel and previous-customer lookup. Provide location selection and optional permission-based address assistance. Prepare a complete feature-specific security design before implementation.
- **Owner-approved enquiry rules:** Name is required and limited to 2–80 characters; mobile is required and accepts an Indian 10-digit number with common `+91`, spaces and hyphen formatting; no OTP is required or authorized. Email is optional and receives syntax validation when supplied. Message is optional and limited to 2,000 characters. Validation errors must be clear, accessible and available in Hindi and English. City/District is replaced by the hierarchical location and location-assisted address requirement below. Pest-control problem is changed from visitor-written-only text to an easy selectable option list; the exact option taxonomy remains a documentation/design subtask and must include a safe “Other / अन्य” path with a short detail field only if separately specified and privacy-reviewed. The requiredness of the pest-problem selection remains required under DEC-BBE-015.
- **Owner-approved location direction:** Provide cascading State → District → Tehsil → Ward selection, with reliable autofill where the selected official data source has verified coverage. Provide an optional live-device-location/map-assisted address-fill path only after an explicit, contextual user permission; allow manual correction and manual entry if permission is denied or location services/data are unavailable. Display/capture the complete address components and postal PIN code where available. Do not imply all wards are covered until source coverage is audited. Map provider, geocoding provider, data-transfer terms, exact company map coordinates and location retention are not selected or approved by this decision.
- **Owner-approved customer-history direction:** The owner wants an owner-only facility to find an existing/previous customer using name, mobile number or address and review the matching prior details. This is an internal Admin Panel capability, not a public customer lookup. Do not fabricate/import guessed customer records. Data source, matching rules, record schema, correction/merge process, lawful basis, privacy notice, retention and access/audit design remain gated; only genuine authorized records may be used.
- **Owner-approved Admin Panel direction:** Add a protected Admin Panel requiring an administrator User ID and password. DEC-BBE-009 remains controlling: the sole administrator/enquiry handler is the project owner; no staff or shared public access is authorized. Credentials must never be committed to Git, stored in plaintext, or included in documentation. Authentication implementation, password hashing, MFA/recovery, session controls, hosting/secrets and authorization tests require a reviewed security architecture before implementation. No credentials are created or requested in this decision.
- **Owner-approved address/public presentation direction:** Show the complete owner-supplied Morena business address, including postal PIN 476001. This confirms the postal PIN in the displayed address; it does not establish exact map coordinates or authorize an inferred map marker. A public map pin must use owner-confirmed coordinates and an approved map provider.
- **Owner-approved design direction:** The website should feel complete, professional, trustworthy and easy for customers to use, with a simple enquiry journey and responsive presentation. This is a quality/design direction, not approval of invented logos, claims, service availability, testimonials, pricing, certifications or unverified work.
- **Security direction:** The owner requested that security be handled properly. This authorizes preparation of a feature-specific security design and acceptance plan, not a claim that controls are implemented or certified. The design must cover secure authentication, least privilege, password hashing, session protection, CSRF where applicable, server-side validation, injection/output safety, rate limiting/abuse resistance, secrets management, encryption in transit, audit events without unnecessary personal-data logging, backups/recovery and incident handling. Security and privacy gates remain release blockers.
- **Acceptance matrix and validation:** The owner's YES responses approve the amended Release 1 acceptance direction and the specific validation items above, superseding conflicting unapproved M-115/M-116 proposal values. Existing DEC-BBE-015 field requiredness remains controlling. Item 5 approves selectable problem options as a concept; the exact taxonomy remains to be proposed and reviewed. Item 4 approves location hierarchy and permission-based map-assisted autofill as a direction; provider, coverage and processing details remain gated.
- **Consequences, risks, and alternatives rejected:** DEC-BBE-017 supersedes conflicting Release 1 exclusions in DEC-BBE-011/-012 and earlier proposals only to the extent explicitly stated here: a protected owner-only Admin Panel and internal customer-history lookup are now in scope; location hierarchy and optional permission-based location autofill are now in scope; full postal address including PIN is required; selectable pest-problem choices replace free-text-only selection. The three public information areas (Contact, Address, Previous Work) and bilingual requirement remain. No staff portal or public customer-data lookup is approved. No live personal-data collection, location access, customer-record import, email transmission, database storage or production operation is authorized until applicable privacy/security/data architecture and qualified-review gates pass.
- **Related requirements, features, modules, commits, and tests:** WREQ-CJ-005; WREQ-CJ-006; WREQ-GEO-002; WREQ-ADM-001; WREQ-SEC-001; DEC-BBE-009, -010, -011, -012, -014, -015, -016; Specifications 31, 32, 34, 36; Testing 18; `testing/test_owner_amended_release_one_decision.py`.
- **Reversal conditions / review date:** Amend only through a subsequent explicit owner decision; preserve this record and all superseded history.

## DEC-BBE-018 — Formal acceptance and closure of Phase 2 requirements baseline

- **Status:** ACCEPTED — PHASE 2 REQUIREMENTS & BUSINESS DISCOVERY CLOSED
- **Date:** 2026-12-28
- **Owner / approver:** Project Owner (explicit response: “Ha complete Karo”, given in direct response to the request to accept the complete M-130 Phase 2 Requirements Baseline).
- **Context and constraints:** M-130 consolidated the Release-1 requirements baseline, all 18 detailed WREQ definitions, the recorded owner decisions DEC-BBE-001–017, OI-00/OI-01–OI-11 dispositions, the bilingual three-area public scope, owner-only Admin/customer lookup direction, location hierarchy and optional permission-based assistance, enquiry rules, data-flow and delivery boundaries, conceptual data model, source/licensing exceptions, security and operational requirements, synthetic acceptance criteria, and downstream evidence gates.
- **Options considered:** Accept the M-130 baseline as the requirements/discovery basis for Phase 3; or withhold acceptance and request amendments. The owner explicitly selected acceptance.
- **Evidence, assumptions, and uncertainty:** Evidence is the owner's explicit “Ha complete Karo” response to the direct M-130 baseline acceptance question on 2026-12-28. Acceptance is limited to the documented requirements baseline and its stated boundaries. It does not resolve any open external evidence or downstream implementation gate.
- **Decision and rationale:** Accept the complete M-130 Phase 2 Requirements Baseline as the authoritative basis for Phase 3 UI/UX design and subsequent gated architecture/implementation work. Formally mark Phase 2 Requirements & Business Discovery 100% COMPLETE and CLOSED.
- **Consequences, risks, and alternatives rejected:** Phase 2 requirements discovery is closed; do not reopen settled requirements without a subsequent owner amendment. Phase 3 may proceed to design, editorial and interaction specifications. Exact public copy/layout/navigation, accessibility verification, complete Ward source and licensing, map/provider choices, privacy/legal review, customer-record source, authentication implementation, secure email provider, physical database, hosting, operational evidence and runtime testing remain downstream gates. This decision does not authorize live personal-data collection/transmission/storage, customer-record import, geolocation activation, provider procurement, credentials, purchases, DNS changes, production deployment or public launch.
- **Related requirements, features, modules, commits, and tests:** M-130; M-131; Specifications 31, 32, 34, 36 and 37; DEC-BBE-001–017; testing/test_m131_phase2_owner_acceptance.py; Phase 2 exit-gate regression tests.
- **Reversal conditions / review date:** Amend only through a subsequent explicit owner decision; preserve this record and all prior history.


## DEC-BBE-019 — Expand public website scope and premium immersive design direction

- **Status:** ACCEPTED — OWNER-DIRECTED WEBSITE SCOPE AND DESIGN DIRECTION; DETAILED DESIGN / SERVICE APPROVALS REMAIN
- **Date:** 2026-12-29
- **Owner / approver:** Project Owner (explicit clarification in the current conversation: first complete all website rules and documentation; only then begin coding; the website must visibly present the pest-control services; the intended experience is unique, colourful, easy to use, premium, graphic-rich and 3D/immersive).
- **Context and constraints:** Earlier records correctly paused website coding, but the execution note was misread as pausing all website planning/documentation. The owner clarified that coding is deferred until the complete rules, requirements and design documentation are finished. The owner also expanded the public website content/design direction beyond the earlier minimal sitemap.
- **Options considered:** (1) Keep the three-area public information scope and defer service presentation; (2) add a public Services experience and document a premium immersive visual direction while preserving all factual, safety, privacy, accessibility and implementation gates. The owner selected option 2.
- **Evidence, assumptions, and uncertainty:** Direct owner instruction in this conversation. The existing 113-row service catalogue is an internal candidate inventory, not proof that BI-BUGS currently offers every candidate. Per-service capability, evidence, compliance, operating method, geographic availability and publication approval have not all been verified. No final palette, logo, imagery, 3D asset, animation or specific rendering technology has been selected.
- **Decision and rationale:** ACCEPTED: (1) the public website shall include a clear Services experience in addition to Contact/enquiry, Business Address and Previous Work; (2) the Services experience shall present the full set of pest-control services that the owner has verified and approved for public representation, with understandable descriptions and distinct visual treatment; (3) the overall design direction shall be distinctive, premium, modern, colourful, graphic-rich, easy to navigate and mobile-first, using purposeful 3D depth/illustration/animation and other immersive effects where technically useful; (4) accessibility, readability, performance, reduced-motion support, truthful claims and simple customer journeys take priority over decorative effects; (5) labels such as “4D/5D” are aspirational language only, not a promise of a literal technical capability; use only effects that can be implemented and tested reliably; (6) all applicable rules, requirements, design specifications, service-content gates and verification must be completed before website coding begins.
- **Consequences, risks, and alternatives rejected:** DEC-BBE-011's three-area sitemap and DEC-BBE-012's no-public-Services default are superseded only to the extent necessary to add the Services experience and its approved service content. Contact, supplied Address, evidence-backed Previous Work, Hindi/English support, the owner-only Admin Panel and all existing security/privacy boundaries remain. The 113 candidate services are not automatically approved for publication; khad-bhandar/fertilizer shops, godowns and fertilizer-stock treatments remain excluded under DEC-BBE-008. Do not claim an unverified service, certification, outcome, guarantee, price, coverage area, opening time or emergency response. Do not sacrifice keyboard/screen-reader access, contrast, reduced motion, mobile performance or ease of use for visual effects. No coding, live personal-data processing, provider procurement, hosting/DNS change or production release is authorized by this decision.
- **Related requirements, features, modules, commits, and tests:** DEC-BBE-008, -011, -012, -016, -017, -018; Specifications 06, 15, 17, 18, 25, 27, 31, 32, 34, 35, 36, 38; service catalogue and Phase 3 design documentation. Documentation-only decision; no website implementation is claimed.
- **Reversal conditions / review date:** Amend only through a subsequent explicit owner decision. Before coding, reconcile every affected specification and verify the final public service inventory and visual design acceptance criteria.

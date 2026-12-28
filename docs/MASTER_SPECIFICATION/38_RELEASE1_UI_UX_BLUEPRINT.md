# BI-BUGS EMPIRE OS-X 2.0
# MASTER SPECIFICATION — 38
# RELEASE 1 UI/UX INTERACTION BLUEPRINT

**Specification ID:** BBEOSX-MS-38
**Specification status:** PHASE 3 DESIGN PROPOSAL — DEC-BBE-019 SCOPE / VISUAL DIRECTION ACCEPTED; DETAILED DESIGN REVIEW OPEN
**Implementation status:** NOT IMPLEMENTED BY THIS DOCUMENT
**Testing status:** DOCUMENTATION REGRESSION ONLY; NO RENDERED UI OR ACCESSIBILITY AUDIT
**Production status:** NOT VERIFIED
**Milestone:** M-132, expanded under M-135 (2026-12-29)
**Authority:** Master Specification
**Controlling decisions:** DEC-BBE-009 through DEC-BBE-019, within their explicit scope
**Related:** Specifications 17, 18, 25, 31, 32, 34, 36 and 37

---

## 1. Purpose and authority

This blueprint converts the accepted Release-1 requirements into a reviewable interaction and page-structure proposal. It is a Phase 3 design artifact, not an owner approval of the remaining choices and not permission to implement live data processing.

The public website scope under DEC-BBE-019 includes four primary experiences:
1. Services — a clear, browsable presentation of owner-verified pest-control services.
2. Contact (including the enquiry form interface).
3. Business Address.
4. Previous Work / Work Record.

This supersedes the earlier three-area sitemap only to add the Services experience. The exact service inventory must be reconciled against the 113-row internal candidate catalogue; candidates are not automatically approved offerings.

The owner-only Admin Panel is an internal capability under DEC-BBE-017. It is not a public website section and must not appear in public navigation.

Hindi and English are both required by DEC-BBE-016. This document does not reopen that decision.

## 2. Proposed information architecture

### 2.1 Public website structure

**Recommended proposal:** a clear public navigation structure for four experiences. The owner has approved the Services scope direction; exact single-page vs multi-page composition remains a design choice for Phase 3.
1. Services
2. Contact and enquiry
3. Business address
4. Previous Work

Proposed anchors/routes must include `#services`, `#contact`, `#address`, and `#previous-work` if a single-page structure is selected.

The existing static shell is only a technical starting point. This proposed one-page structure must not be described as owner-approved until the owner accepts it. Do not add unapproved Home, About, Service Areas, FAQ, staff portal, customer portal, booking, payment or other public pages. Services is now expressly included by DEC-BBE-019.

### 2.2 Public header and navigation wireframe

Desktop proposal:
- Plain-text company identity: **BI-BUGS Pest Control Services Pvt Ltd**.
- Four navigation links matching Services, Contact/enquiry, Business Address and Previous Work.
- A clearly labelled Hindi / English language control.
- Visible phone and email contact actions using only owner-supplied details.
- A clear Enquiry action that moves focus/viewport to the Contact form.

Mobile proposal:
- Compact header with the same plain-text identity.
- A keyboard- and screen-reader-operable menu control for the same four public experience links.
- Language control remains discoverable without requiring a wide header.
- Phone/email actions remain available in the Contact section; avoid crowding the header.
- No sticky overlay may obscure headings, form controls or keyboard focus.

### 2.3 Language control behavior — proposal only

Recommended behavior for owner review:
- Use an explicit, labelled two-option control: हिन्दी and English.
- Keep the visitor on the same page and same section when switching language.
- Translate all visible first-release interface copy, navigation labels, form labels, validation messages, address labels and empty-state text consistently.
- Do not mix Hindi and English within a selected language except proper names, phone numbers, email addresses and unavoidable technical terms.
- Persist the visitor's explicit choice for the current browser using a privacy-minimal preference only after the implementation's storage/privacy review. If persistence is not approved, retain the selection for the current page session only.
- Do not silently infer a language preference from location or collect location data for this purpose.

**Still requires owner choice:** initial/default language (Hindi or English, or a neutral choice screen), whether the selection persists beyond the current page session, and the exact control presentation. Browser-language auto-selection is not assumed.

## 3. Contact section and enquiry form wireframe

### 3.1 Section order

1. Heading and short approved purpose statement.
2. Phone contact actions:
   - 7049967806
   - 7869120139
3. Email contact action: bibugspest24@gmail.com
4. Enquiry form with visible labels and required/optional indicators.
5. Privacy information only after qualified review approves the notice and its destination.
6. A non-operational/pre-release state until the privacy, security, provider, mailbox and owner processing gates are satisfied.

No WhatsApp, OTP, CAPTCHA, analytics, marketing opt-in, file upload, payment, appointment slot or third-party widget is added by this blueprint.

### 3.2 Form field order and current rules

| Order | Field | Requiredness | Current controlling rule / UI treatment |
|---|---|---|---|
| 1 | Name | Required | 2–80 characters; visible required indicator |
| 2 | Mobile number | Required | Indian 10-digit mobile; common +91, spaces and hyphens accepted; no OTP |
| 3 | Email | Optional | Syntax validation only when supplied |
| 4 | State | Optional unless later explicitly approved otherwise | First level of State → District → Tehsil → Ward hierarchy |
| 5 | District | Optional unless later explicitly approved otherwise | Dependent on State |
| 6 | Tehsil | Optional unless later explicitly approved otherwise | Dependent on District |
| 7 | Ward | Optional unless later explicitly approved otherwise | Dependent on Tehsil; do not populate from an unverified source |
| 8 | Current-location assistance | Optional and separate | Only after explicit visitor permission and provider/privacy/security approval; manual entry/correction remains available |
| 9 | Pest-control problem | Required | Select one approved problem choice; exact taxonomy remains editorial proposal pending owner review |
| 10 | Message | Optional | Maximum 2,000 characters |

The location hierarchy replaces the former free-text City/District field direction under DEC-BBE-017. Do not silently add a mandatory location requirement. Do not show fabricated or incomplete Ward options as authoritative. The available OGD snapshot has no Ward rows; a verified Ward source and data/licensing gate are required before the complete selector can be activated. Until then, the form design must show a clear manual fallback proposal rather than pretending the full hierarchy is available.

### 3.3 Proposed problem-choice list

The M-120 proposed choices are:
- Termites / दीमक
- Cockroaches / कॉकरोच
- Rats or mice / चूहे
- Mosquitoes / मच्छर
- Bed bugs / खटमल
- Ants / चींटियाँ
- Flies / मक्खियाँ
- Bees or wasps / मधुमक्खी या ततैया
- Wood-damaging insects / लकड़ी को नुकसान पहुँचाने वाले कीट
- Pipeline, drain or sewer pest issue / पाइपलाइन, नाली या सीवर में कीटों की समस्या
- Multiple pest problems / एक से अधिक प्रकार के कीटों की समस्या
- Other / अन्य समस्या
- Not sure — need help identifying / पता नहीं — पहचानने में सहायता चाहिए

This list is a proposed bilingual taxonomy, not a claim that every listed service is available. The exact labels/order and the behavior after selecting Other require owner review. Do not add an unapproved conditional free-text field.

### 3.4 Validation and feedback states

The UI proposal defines:
- Default state with visible labels and required/optional text.
- Field-level error state with a concise Hindi or English correction instruction.
- Form-level summary that links to invalid fields and does not rely on colour alone.
- Keyboard focus moved to or announced at the first invalid field without discarding valid entries.
- Disabled/unavailable state when a required authoritative data source is not available.
- Submitting state only after a future approved live endpoint exists.
- Confirmed outcome state only when the approved delivery system provides the evidence required by M-128.
- Failure and unknown-outcome states that never claim success and do not encourage unsafe duplicate retries.

Before the processing gate passes, the form may be shown only as a non-operational design/prototype. It must not accept, store, transmit or email real visitor data. No fake success message is permitted.

## 4. Business Address section wireframe

Display only the supplied address, with clear line breaks:

**Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001.**

Provide Hindi and English equivalents with the same factual meaning. Do not invent a map pin, latitude/longitude, directions, opening hours, branch, service coverage or nearby landmark beyond the supplied address. A map or geocoding embed is excluded until its provider, privacy impact, data region, licensing and owner approval are resolved.

## 5. Previous Work section wireframe

The section is part of the approved public sitemap, but entries are evidence-gated.

When no completed job has both genuine owner-supplied evidence and publication permission, display a neutral bilingual empty state. Proposed meaning:
- English: “Previous work examples will be added after the details and publication permission are verified.”
- Hindi: “पिछले कार्यों के उदाहरण, विवरण और प्रकाशन की अनुमति सत्यापित होने के बाद यहाँ जोड़े जाएँगे।”

Do not create sample customers, job dates, locations, photographs, outcomes, ratings, testimonials, before/after claims or logos. Do not make the section disappear merely because it has no entries unless the owner separately approves a sitemap change.

## 6. Owner-only Admin Panel — conceptual screens

This is an internal, protected capability and is not linked from public navigation.

Proposed screen sequence:
1. Sign-in screen with User ID and password fields.
2. Authentication failure, locked/temporarily unavailable and session-expired states that do not reveal whether a User ID exists.
3. Owner dashboard with only the minimum functions accepted in DEC-BBE-017.
4. Customer lookup screen supporting the owner-approved search keys: name, mobile number or address.
5. Search results and no-results states with bounded result display.
6. Customer record detail view only after the customer source, lawful basis, data model, authorization and audit controls are approved.

There is one owner/admin. No staff accounts, roles, public customer lookup, self-registration or password-reset-by-email flow is inferred. Do not display real customer data in prototypes or tests. Do not put credentials, password examples, tokens or customer records in repository files. Login implementation, MFA/recovery, session controls, rate limits and server-side authorization remain security design/implementation gates; a hidden URL or frontend-only password check is not security.

## 7. Visual design system — premium immersive direction; exact brand tokens remain under review

The site shall feel distinctive, premium, modern, colourful, graphic-rich, trustworthy and easy to use. Use purposeful 3D depth, dimensional illustrations, layered compositions, smooth transitions and immersive visual storytelling where they improve understanding or engagement. Avoid fear-based pest imagery, exaggerated claims, visual clutter and decorative elements that compete with the enquiry task. This is a design direction, not approval of any specific palette, logo, asset or rendering technology.

Proposed token categories:
- Semantic colours: primary, secondary, background, surface, text, muted text, border, focus, success, warning and error.
- Typography roles: display/section heading, body, form label, helper/error text and navigation.
- Spacing scale: consistent compact, standard, spacious and section spacing.
- Shape: restrained corner radius and consistent control height.
- Focus: high-visibility outline not removed by custom styles.
- Motion: short, non-essential transitions with reduced-motion support.
- Icons: consistent, labelled when interactive; never rely on icon alone.

No specific colour palette, logo, font family, icon pack, imagery, brand mark or 3D asset is approved by this document. “4D/5D” is an aspirational description only; do not claim literal capabilities. Select practical effects only after performance, accessibility and device testing. The historical navy/neutral/green palette remains a proposal only. Prefer a system font stack until owner-approved font assets exist. Use only company-owned or properly licensed images.

## 8. Responsive behavior proposal

Use content-driven breakpoints rather than treating a particular device model as the design target:
- Narrow mobile: single-column content; full-width form controls; no horizontal scrolling.
- Wide mobile / small tablet: retain one-column form; allow header/navigation to reorganize without hiding language selection.
- Tablet / desktop: centered readable content width; address/contact may sit beside each other only when reading order remains logical; form fields may use two columns only where labels and errors remain clear.
- Large desktop: do not stretch paragraphs or form controls across the entire viewport.

Candidate breakpoint values may be selected during visual prototyping; they are not fixed owner-approved requirements. Test at minimum a narrow 320 CSS-pixel viewport, common mobile widths, tablet and desktop widths. This is a proposed test matrix, not proof of responsive compliance.

## 9. Accessibility and interaction acceptance checklist

A future rendered design review must verify:
- Semantic landmarks, one clear page heading hierarchy and meaningful section headings.
- Skip link and logical reading/focus order.
- Keyboard access to every navigation, language and form control.
- Visible focus that is not obscured by sticky headers or overlays.
- Programmatic labels, required/optional status and field-error association.
- Hindi/English language metadata applied correctly to the rendered content.
- Screen-reader announcement for validation, loading and confirmed/failed states.
- Contrast measured against the selected accessibility target; never communicate state by colour alone.
- Touch controls usable without accidental activation.
- Zoom/reflow without loss of content or functionality.
- Reduced-motion preference respected.
- No inaccessible CAPTCHA, forced location permission or keyboard trap.
- No public exposure of Admin Panel or customer data.

WCAG 2.2 AA remains a proposed target from earlier design work, not an owner-confirmed conformance claim and not a certification. Actual conformance requires a rendered implementation and test evidence.

## 10. Services experience and publication controls — DEC-BBE-019

The public Services experience must make the breadth of BI-BUGS pest-control work understandable and easy to browse. The intended design includes a service overview, clear category grouping, a dedicated detail presentation for each approved service, plain-language problem/solution/process information, relevant original or licensed graphics, and a clear Contact/enquiry action. Avoid implying that a problem category is necessarily an available treatment.

The controlled 113-row catalogue is a candidate inventory only. Before a candidate appears as an offered service, record owner confirmation of actual capability, method/scope, evidence, applicable compliance/safety requirements, service limitations, geographic availability and approved bilingual public wording. Exclude all fertilizer/khad-bhandar shop, godown and fertilizer-stock work under DEC-BBE-008. Where approval/evidence is missing, do not publish it as an available service; retain it in the internal review register.

The Services experience must support responsive browsing, keyboard and screen-reader use, meaningful headings, accessible controls, reduced-motion preferences, sufficient contrast, optimized assets and graceful fallback when 3D/WebGL or animation is unavailable. Core service information must remain readable without animation or 3D rendering. Do not use motion that causes discomfort or blocks the enquiry journey.

## 11. Detailed four-experience design specification — M-136

This section converts the accepted four-experience scope into repeatable page/section templates. It is a design specification proposal; it does not approve a specific logo, palette, font, 3D asset, route composition or public claim.

### 11.1 Shared shell and navigation

- Persistent brand area: text identity plus owner-approved logo only when supplied/cleared; never fabricate a certification or partner mark.
- Primary navigation exposes exactly four experiences: Services, Contact/enquiry, Business Address and Previous Work. A single-page implementation uses the four anchors already named in Section 2; a multi-page implementation must preserve equivalent navigation and page titles.
- Header contains one primary enquiry action. Phone/email remain visible in Contact and must use the exact owner-supplied details.
- Mobile navigation opens/closes by keyboard and touch, announces expanded state, closes on Escape, returns focus to its trigger and never traps focus.
- Footer repeats only verified contact and navigation details. Do not add unapproved social accounts, hours, emergency promises, branch locations or service-area claims.

### 11.2 Services experience template

1. Introductory heading and short factual explanation of how to browse services; no blanket “all services available everywhere” claim.
2. Category navigation/filter using only categories with at least one individually approved public service; filters must be keyboard-operable and have a clear reset.
3. Service cards generated only from rows whose publish status is `APPROVED_FOR_PUBLICATION`; each card shows approved name, concise bilingual description, scope/limitations and a relevant licensed/owned visual.
4. Service detail pattern: problem addressed; included inspection/treatment scope; approved method summary; preparation/re-entry or site restrictions only where qualified and approved; geographic availability; limitations/exclusions; clear enquiry action.
5. If no services have passed publication gates, show a neutral “service details are being verified” state rather than an empty catalogue that implies failure or a fabricated service list.
6. Pipeline/infrastructure entries must clearly distinguish pest treatment from cleaning, plumbing, structural repair or utility maintenance. Never imply potable-water, food-stream or HVAC treatment absent a specifically lawful and technically approved method.
7. No automatic publication from the 113-row candidate inventory. The companion CSV `data/SERVICE_PUBLICATION_APPROVAL_MATRIX.csv` is the row-level review register; its blank/pending evidence fields are intentionally not populated with assumptions.

### 11.3 Contact/enquiry experience template

- Keep the previously approved field order and requiredness; show one-column form controls on narrow screens and only group fields into columns where labels/errors remain unambiguous.
- Put phone/email alternatives before or beside the form without making the form feel compulsory.
- Show privacy notice only after approved legal/privacy review; do not present an unapproved checkbox as consent.
- The current preview remains non-operational. No real-data submit, success, email-sent or stored-record state is rendered until the processing and delivery gates pass.
- Error summary links to fields; errors explain correction in the active language; entered values are not discarded by validation failures.

### 11.4 Business Address experience template

- Show the exact supplied postal address with readable line breaks and bilingual equivalent text.
- Do not display an inferred map pin, map embed, route, travel time, opening hours or branch marker.
- A future map is a separate optional enhancement requiring owner-confirmed coordinates, provider/licensing/privacy review and explicit approval; the address remains available as text if maps are unavailable.

### 11.5 Previous Work experience template

- Each published case requires genuine job evidence, owner verification, customer/third-party publication permission where applicable, accurate scope/date/location disclosure and approved bilingual caption.
- No stock image may be represented as BI-BUGS work. No AI-generated image may be represented as a real completed job.
- If no case passes all gates, preserve the approved neutral bilingual empty state. Do not fabricate customer identities, before/after comparisons, ratings, results or testimonials.

### 11.6 Visual system and graphics production rules

- Define semantic tokens before selecting decorative colours: primary/secondary, canvas/surface, text/muted, border, focus, success/warning/error. Verify text and control contrast after palette selection; do not encode meaning by colour alone.
- Use a restrained hierarchy: one display style, section heading, card heading, body, label and helper/error styles. Prefer legible system fallbacks; load a custom font only after licence, Hindi glyph coverage and performance are verified.
- Use original vector/illustrative pest and building graphics, diagrams and depth layers where they clarify the service. Avoid frightening close-up pest imagery, unsafe pesticide depictions and misleading treatment-result imagery.
- 3D may be used for a hero illustration or a small number of explanatory scenes; service facts, navigation and forms remain HTML text/controls and work when 3D is disabled. Do not make WebGL a prerequisite for reading or enquiring.
- Animation is short, purposeful and non-essential. Respect `prefers-reduced-motion`; provide a static alternative and avoid autoplaying large cinematic sequences, parallax that impairs reading, flashing or scroll-jacking.
- Asset register must record source, creator, licence/permission, attribution, language variants, dimensions, compression and replacement/fallback. No unlicensed stock or third-party logo.

### 11.7 Mobile, low-power and graceful fallback

- Start with a single-column 320 CSS-pixel layout; no horizontal page scrolling. Controls target at least 44×44 CSS px where practical; maintain visible focus and adequate spacing.
- On constrained devices, disable decorative 3D, reduce animation, use static responsive images and preserve all content and enquiry access.
- Lazy-load below-the-fold imagery and 3D; reserve dimensions to prevent layout shifts; use modern compressed formats with responsive sizes and a conventional image fallback.
- Never require motion, hover, high bandwidth, precise location or a powerful GPU to access a service description or contact detail.

### 11.8 Proposed performance budgets and acceptance evidence

These are engineering targets for later rendered testing, not measured current results or owner-approved guarantees:
- Core Web Vitals target at the 75th percentile: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 on representative mobile traffic.
- Initial critical-path transfer target ≤ 1.5 MB compressed, excluding explicitly user-triggered optional media; review and revise against measured device/network evidence.
- No blocking 3D/WebGL bundle on the initial text/form path; defer optional 3D until after core content is usable.
- Test current Android Chrome and at least one lower-powered Android profile, plus desktop Chromium/Firefox/WebKit where available; document actual browser/device versions and network profile.
- Capture keyboard-only, screen-reader, 200% zoom/reflow, reduced-motion, contrast, 320 px viewport and no-WebGL/no-JavaScript fallback evidence. A checklist alone is not conformance proof.

### 11.9 Content and publication matrix contract

The CSV matrix contains one row for each WDS-001–WDS-113 candidate and separate fields for capability confirmation/evidence, method/scope, safety/compliance evidence, geographic coverage, limitations, English/Hindi public copy, owner approval reference/date and publish status. Current generated rows are deliberately `BLOCKED`; public copy is not drafted before capability verification. Only the owner may confirm business capability/publication; qualified reviewers must supply applicable safety/compliance evidence. A changed row must be traceable to dated owner evidence and pass the catalogue gate before publication.

## 12. Owner review decisions still required

The following items are deliberately presented as review choices, not silently accepted:
1. Choose the final navigation/composition for the four public experiences; the Services scope itself is owner-approved.
2. Choose the initial language behavior: Hindi default, English default, or neutral/no preselected language.
3. Choose language preference persistence: current page only or remembered browser preference (subject to privacy review).
4. Review the exact bilingual public copy and problem-choice labels/order.
5. Approve a visual direction or supply existing brand assets; no official palette/logo is assumed.
6. Review the Previous Work empty-state wording.
7. Review the proposed mobile/desktop navigation treatment and responsive composition.

The owner may approve items individually or request changes. Approval of this blueprint would not approve live form processing, location-provider use, customer-data import, Admin authentication deployment, hosting, DNS, purchases or public launch.

## 13. Downstream implementation and release gates

Before coding a live feature, its detailed requirements and architecture/security review must pass. Before real enquiry processing, the privacy purpose/lawful basis/notice/rights, provider/processor/data region, mailbox controls, sender-domain evidence, security controls, synthetic end-to-end tests and explicit owner processing approval must pass. Before location activation, authoritative State/District/Tehsil/Ward source coverage, licensing, provider/privacy review and owner approval must pass. Before customer lookup, the customer source/lawful basis, data schema, access control, encryption, audit and retention controls must pass. Before public release, rendered accessibility/responsive/browser testing, operational readiness, backup/monitoring/rollback and separate owner release authorization must pass.

## 14. M-132 / M-136 completion evidence and boundary

M-132/M-136 design documentation is complete only when this blueprint is internally consistent with DEC-BBE-009–019, the four-experience public scope, the bilingual requirement, approved form field rules, owner-only Admin boundary, data-source limitations and all downstream safety gates; focused regression tests pass; and the exact changed files are committed and remote-sync verified.

M-132/M-136 documentation does **not** mean:
- the website or Admin Panel has been implemented;
- the visual brand or final copy has been owner-approved;
- the Ward hierarchy or map provider is ready;
- real customer data can be collected, transmitted, stored or imported;
- privacy/legal/security review is complete;
- the website is hosted, deployed or production-ready.

---

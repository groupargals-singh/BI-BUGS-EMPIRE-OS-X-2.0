# BI-BUGS EMPIRE OS-X 2.0 — Implementation Blueprint

**Purpose:** One execution plan for moving from the verified repository baseline to a working Release-1 website and its minimum supporting business system.
**Baseline revision audited:** `b2b826a8ff6de5b4b8c62866df1df1706b4d57da` (`main`, 2026-12-29).
**Status:** Implementation plan; not evidence that any listed future capability exists.

## 1. Execution decision

The accepted Phase 1 documentation and Phase 2 requirements baseline are preserved as historical and controlling records. Stop expanding documentation-only work. Use this blueprint to organize implementation. Existing requirements, owner decisions, exclusions, security boundaries and source-data evidence remain binding. Do not delete source-of-truth decisions, requirements, data manifests, security specifications or test evidence merely because implementation is beginning. Incomplete proposals are not approvals and must not be presented as completed product capabilities.

Coding may proceed in isolated development and synthetic-data environments. Real enquiry/customer data collection, transmission, storage, location access, email delivery, provider procurement, hosting/DNS changes and production launch remain blocked until their specific approval and verification gates are met.

## 2. Verified repository baseline

At the audited revision:

- `frontend/` contains exactly three product UI source files: `index.html` (81 lines), `assets/css/styles.css` (5 long/minified lines; about 16.5 KB), and `assets/js/main.js` (49 lines), plus a README.
- The frontend is a static preview with three experiences: Contact/enquiry, Business Address and Previous Work. The Services experience added by DEC-BBE-019/M-136 is not yet implemented in the frontend.
- The enquiry form is preview-only. It prevents submission and does not call an API, send email, write a database or persist form values.
- Hindi/English switching, responsive CSS, mobile navigation, skip link, keyboard focus styles and reduced-motion CSS exist. Language preference is in-memory only.
- The address graphic is illustrative, not a real map or verified map pin. Previous Work is an honest empty state.
- There is no application backend, API, database schema/migration, owner authentication runtime, Admin Panel runtime, email provider integration, deployment configuration or mobile application. The corresponding directories contain only `.gitkeep` placeholders.
- `scripts/` contains 25 Python data-import, data-build, audit and validation utilities (2,820 source lines); these are project/data tooling, not website backend code.
- `testing/` contains 44 Python test files (2,530 source lines). The current 258 passing tests mainly verify documentation, data tooling, source gates and static frontend behavior; they are not browser end-to-end or production security evidence.
- No frontend package manifest or application dependency lockfile is present. The current frontend is dependency-free.
- Location reference datasets and audit outputs exist. Official OGD District/Sub-District hierarchy validation reports 785 districts, 7,151 subdistricts and 36 States/UTs with no parent orphans/mismatches. Ward coverage is not present. Dataset licence/redistribution and freshness still require source-specific review.
- The service publication matrix contains 113 candidate rows; all 113 are blocked. It is not an approved public service list.
- Local `main` and `origin/main` were equal at the audited revision; worktree was clean. No additional local changes were found in the tracked working tree.

## 3. Existing implementation: exact scope and limitations

### 3.1 Implemented frontend behavior

1. Single-page HTML shell and responsive CSS.
2. Custom CSS shield/home hero illustration; no approved brand logo asset.
3. Hindi/English text switcher with static `data-hi`/`data-en` content.
4. Mobile navigation toggle and close-on-navigation behavior.
5. Owner-supplied phone, email and Morena postal address presentation.
6. Enquiry form controls for name, mobile, optional email, disabled location placeholders, required problem selection and optional message.
7. Native browser validity check and preview-only feedback; no submission.
8. Previous Work empty state; no fabricated project entries.
9. Reduced-motion CSS and visible focus styles.

### 3.2 Known gaps to address during implementation

- Services experience and service detail/category navigation are absent from the rendered prototype.
- Existing form does not implement the complete approved field journey, full address/PIN capture, owner-approved bilingual error handling or final validation contract. `type=tel` alone does not validate an Indian mobile number.
- No real State → District → Tehsil → Ward selector; current controls are disabled. Ward source is unavailable in the imported official hierarchy.
- No persistent language preference; exact default/switcher behavior remains an editorial/UI choice to settle in implementation within the Hindi/English requirement.
- CSS is heavily minified and hard to maintain; named fonts are not bundled or explicitly loaded.
- No real 3D/WebGL scene exists. Current hero artwork is CSS illustration only.
- Existing tests inspect source strings. They do not exercise a real browser, screen reader, device layout, network behavior or runtime accessibility.
- No production content approval for the 113 candidate services, no verified Previous Work evidence/permissions and no final brand asset package.

## 4. Product architecture and technology baseline

### 4.1 Minimum Release-1 architecture

```text
Public browser
  └── Responsive bilingual frontend
       ├── Services (only approved entries)
       ├── Contact / enquiry form
       ├── Business address
       └── Previous Work (evidence-gated)
             |
             v
       HTTPS application API
         ├── Public enquiry intake (strict allowlist)
         ├── Public approved-content read endpoints
         ├── Location catalogue read endpoint
         └── Owner-only Admin API (separate authorization boundary)
             |
             +── Relational database (separate enquiry/customer domains)
             +── Approved email-delivery adapter (only after provider gate)
             +── Versioned reference-data import/update process
```

The public browser must never access customer-history search or administrative data. Hiding Admin links is not authorization. Every privileged request must be checked server-side.

### 4.2 Recommended implementation baseline

- Frontend: semantic HTML, maintainable CSS and modular vanilla JavaScript initially; retain the dependency-free approach until a measured requirement justifies a framework.
- Backend: Python with FastAPI, typed request/response schemas and explicit service boundaries. Existing Python scripts are utilities, not an application backend.
- Database: PostgreSQL for the persistent application data model; use isolated local development/test instances and synthetic fixtures first. Do not connect production data or choose a managed hosting vendor in this step.
- API: versioned JSON endpoints, strict request schemas, server-side validation, bounded payloads, safe errors and explicit authorization.
- Tests: Python unit/integration tests plus browser automation for actual user journeys; all fixtures synthetic.
- Configuration: environment-based settings; secrets excluded from Git and logs. No credentials in frontend assets.
- External services: no map, geocoder, email, analytics, CAPTCHA, SMS, WhatsApp or payment integration until separately selected and approved.

## 5. Implementation parts and completion gates

### Part 0 — Repository baseline and development foundation

**Maps to:** Phase 4 (foundation/security) and Phase 13 (test foundation).

Tasks:
- Preserve the current preview and create a reproducible development/test command set.
- Introduce clear frontend, backend, database, configuration and test layouts without deleting useful data tooling.
- Add environment example files containing placeholders only; add secret scanning and dependency inventory.
- Establish formatting, linting, test and build checks.

Done when: a clean checkout can run documented checks; no secret is committed; existing 258-test baseline remains green or any intentional test change is explained.

### Part 1 — Public website design-system implementation

**Maps to:** Phase 3 completion and Phase 7 frontend.

Tasks:
- Refactor the existing page into maintainable shared components/sections while preserving verified contact/address facts.
- Implement all four public experiences: Services, Contact/enquiry, Business Address and Previous Work.
- Build a distinctive visual system: palette, type scale, spacing, cards, buttons, icon/illustration language and responsive grid.
- Add purposeful CSS/SVG 3D-style depth and motion only where it improves clarity; keep text-first, reduced-motion and low-power fallbacks. No heavy WebGL dependency by default.
- Implement Hindi/English parity for all public UI and form states.
- Implement mobile/tablet/desktop navigation and keyboard/screen-reader semantics.

Done when: four experiences render correctly at agreed viewports; navigation and language controls work; no unsupported claim or fabricated asset appears; browser and accessibility checks pass.

### Part 2 — Approved service-content system

**Maps to:** Phase 3 and Phase 7.

Tasks:
- Convert the service matrix into a structured internal content source with stable IDs and explicit publication status.
- Display only entries that have owner-confirmed capability, evidence, method/scope, safety/compliance review as applicable, limitations, confirmed geographic availability and approved Hindi/English copy.
- Provide category/detail templates and enquiry links without implying unapproved availability.
- Keep pipeline pest-control distinct from plumbing, cleaning, structural or utility maintenance.
- Keep fertilizer/khad-bhandar excluded.

Done when: each visible service maps to an approved record; blocked entries are not exposed publicly; tests prove that missing evidence or approval blocks publication.

### Part 3 — Enquiry and location frontend behavior

**Maps to:** Phase 7.

Tasks:
- Implement the approved six enquiry concepts and requiredness: Name (required, 2–80 characters); Mobile (required, Indian 10-digit, accepts common spaces/hyphens and optional +91); Email (optional, syntax-checked if supplied); location/address path (optional hierarchy selection with complete address/PIN requirements as specified); pest problem (required selectable option); Message (optional, max 2,000 characters).
- Do not add unapproved fields, uploads, OTP, payment, appointment or third-party tracking.
- Implement bilingual field errors, focus management, safe form states and accessible status messaging.
- Use verified State/District/Tehsil reference IDs only. Since Ward data is absent, never fabricate Ward options; keep a clear manual locality/address fallback until an authoritative Ward source and licence are approved.
- Do not activate device geolocation or a map provider without explicit permission UX and provider/data-transfer approval.

Done when: all 20 documented synthetic validation cases pass; parent-child location integrity is enforced; no browser storage or network submission occurs before the backend/data gates permit it.

### Part 4 — Backend/API foundation

**Maps to:** Phase 4 and Phase 6.

Tasks:
- Create FastAPI application entry point, settings, health endpoint and versioned API routing.
- Define public approved-content and location read contracts.
- Define enquiry request/response contract with strict server-side validation, request-size ceiling, rate-limit design and safe errors.
- Separate public routes from owner-only Admin routes; default deny.
- Add correlation IDs and privacy-safe operational logging; never log full enquiry bodies or secrets.

Done when: API contract tests, invalid-input tests, abuse-control tests and authorization-negative tests pass using synthetic data.

### Part 5 — Database and owner-only Admin foundation

**Maps to:** Phase 5, Phase 4 and Phase 8.

Tasks:
- Implement versioned migrations and minimal Customer/Enquiry separation; do not auto-promote every enquiry to a customer.
- Define source, purpose, lifecycle, retention, correction/export/restriction/deletion and backup/restore behavior before any real records.
- Implement exactly one owner account; no public signup, staff accounts or shared credentials.
- Use adaptive password hashing, secure HttpOnly/SameSite cookies, session rotation/expiry, CSRF protection where applicable, login/recovery rate limits and per-request server-side authorization.
- Build owner dashboard and customer lookup against synthetic fixtures first; audit access without logging sensitive field contents.

Done when: migrations and restore tests pass; unauthenticated/non-owner access is denied; cross-record access tests pass; no credentials or real customer records enter Git.

### Part 6 — Enquiry delivery integration

**Maps to:** Phase 6 and Phase 10.

Tasks:
- Keep the only designated destination `bibugspest24@gmail.com` and owner-only handling rule.
- Compare and select a provider only after provider, data-region, subprocessor, mailbox MFA/recovery, privacy and contractual review.
- Implement delivery state semantics: not sent, validation rejected, provider accepted, provider rejected, unknown outcome, delivered/bounced only where provider evidence supports the label.
- Do not blindly retry ambiguous timeouts; prove idempotency/status reconciliation first.
- Keep phone fallback visible; do not invent response-time promises.

Done when: synthetic provider integration tests prove success, rejection, timeout, duplicate protection, outage recovery and truthful user messaging; owner approves activation separately.

### Part 7 — End-to-end QA and release readiness

**Maps to:** Phase 13 and Phase 14.

Tasks:
- Browser end-to-end tests for all four public experiences, bilingual controls, enquiry states and owner-only Admin.
- Mobile/desktop browser matrix, accessibility review, reduced-motion checks and performance budgets.
- Security review: injection/XSS, CSRF, authorization/IDOR, rate limits, secrets, logs, session/recovery and dependency checks.
- Privacy/legal and provider evidence; backup restore, incident and rollback rehearsal.
- Hosting/domain/provider choices and production deployment only after explicit owner authorization.

Done when: all release acceptance tests pass on a recorded commit, unresolved risks are disclosed, restore/rollback is demonstrated and the owner explicitly approves production release.

## 6. Required repository structure as implementation grows

```text
frontend/
  index.html
  assets/css/
  assets/js/
  assets/images/
backend/
  app/main.py
  app/api/v1/
  app/core/
  app/schemas/
  app/services/
  app/security/
database/
  migrations/
  schema/
  seeds/synthetic/
testing/
  unit/
  integration/
  browser/
  security/
scripts/                 # retain data import, audit and validation utilities
docs/                    # accepted requirements, decisions and this blueprint
```

Do not create empty modules for speculative future features. Add each module only when its part begins.

## 7. Non-negotiable boundaries carried into code

- Sole owner is the only Admin and enquiry handler; no staff portal or public customer lookup.
- Only owner-approved service claims and real, permission-cleared Previous Work evidence may be public.
- No fertilizer/khad-bhandar work.
- No fabricated locations, Ward records, service coverage, map coordinates, testimonials, certifications, guarantees, prices, hours or response promises.
- No real customer/enquiry data in development, tests, screenshots, Git or logs; synthetic data only until all data-processing gates pass.
- No provider, map/geocoder, analytics, CAPTCHA, OTP/SMS, WhatsApp, payment, hosting or DNS activation without its own approval.
- No credentials or secrets in source control; no sensitive tokens in browser storage.
- No claim of secure, compliant, accessible or production-ready without the corresponding actual test/review evidence.

## 8. First coding sequence

1. Start with Part 1 against the existing frontend, not a rewrite from zero: make the CSS maintainable, preserve verified working behaviors, and add the missing Services experience plus shared four-experience navigation.
2. Add browser-level tests before expanding interactions.
3. Implement Part 2 publication gating so the UI cannot accidentally expose the 113 blocked candidates.
4. Implement Part 3 frontend form/location behavior in preview mode only.
5. Then implement Parts 4–6 in dependency order, using synthetic data until the separate privacy/provider/owner gates pass.
6. Complete Part 7 before any production activation.

## 9. Change and completion rule

A part is complete only when its code, tests and acceptance evidence are present, the existing regression suite passes, the exact changed files are reviewed, and the commit is pushed and verified on GitHub `main`. Do not mark a part complete because a folder, specification, placeholder or static mockup exists. Do not start a later dependent part while the current part has failing acceptance criteria.

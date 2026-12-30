# BI-BUGS website frontend — Release 1 static preview

A dependency-free, mobile-first public website prototype for BI-BUGS Pest Control Services Pvt Ltd. The current implementation includes problem discovery, a bilingual pest knowledge library, Services (approval-gated catalogue state), Contact/enquiry, Business Address, and Previous Work.

## Run locally

From the repository root:

```bash
python -m http.server 8080 --directory frontend
```

Open `http://127.0.0.1:8080` on the development device/browser.

## Implemented in the static preview

- Visual-first responsive design with a photographic hero, layered CSS 3D perspective, floating glass information cards, and a three-image showcase for inspection, safety and property care. The illustrative stock visuals are AI-generated and are explicitly not presented as BI-BUGS employees, customers or completed work. The source offers free commercial use; attribution is optional. Source pages: https://photosforbusinesses.com/photo/technician-inspecting-baseboard-with-flashlight-23515/, https://photosforbusinesses.com/photo/pest-control-technicians-in-protective-gear-working-23112/, and https://photosforbusinesses.com/photo/technician-with-black-sprayer-on-porch-23347/. No unapproved logo, certification, ratings, testimonials or service claims. Motion respects reduced-motion settings and is reduced on touch/mobile.
- Hindi and English content switcher; language choice is in-memory only and is not persisted. Accessible labels and field placeholders switch with the selected language.
- Accessible mobile navigation with Escape-to-close and focus return, skip link, semantic landmarks, visible keyboard focus, and reduced-motion support.
- Owner-supplied phone numbers, official email, and Morena business address.
- Enquiry form interface with the approved field categories and bilingual pest-problem choices with stable language-independent option values, including pipeline/drain/sewer issues; optional manual service-address and postal-PIN fields provide a fallback while the unverified locality selectors remain disabled.
- The form is preview-only: name length and Indian 10-digit mobile formats (optional +91 and common separators) are validated in the browser, but submission is prevented; no network request, browser storage, email, or customer-data persistence occurs.
- State and location hierarchy controls remain disabled until authoritative source coverage, Ward data, licensing, privacy, and security gates are met.
- Interactive bilingual problem guide covers the existing enquiry problem categories and pre-fills the form without implying that a blocked service is available. A separate eight-topic bilingual pest knowledge library explains general observable clues and basic safety boundaries; it is educational, not a diagnosis.
- Four-step owner-led enquiry journey, truthful FAQs, and persistent mobile call/enquiry actions.
- Services has a public-facing, bilingual verification state; no candidate service is advertised as available while the 113-row approval matrix remains blocked. Pipeline/drain/sewer pest-control is explicitly distinguished from plumbing, cleaning and utility maintenance.
- Previous Work remains an honest empty state until genuine evidence and publication permission are provided.
- No third-party analytics, maps, geolocation, CAPTCHA, external form service, or payment integration.

## Not implemented / not authorized yet

- Public launch, domain, DNS, hosting, or deployment.
- Live enquiry submission, backend/API/database, email provider, customer records, or data retention workflow.
- Owner Admin authentication/session management and customer lookup runtime.
- Geolocation, map/geocoding provider, Ward catalogue, or active coverage selector.
- Public service catalogue, pricing, hours, certifications, work examples, or claims without owner evidence and approval.

This is a development preview, not a production website. Do not enter real customer personal information. Live processing must remain disabled until the applicable privacy, legal, security, provider, mailbox, and owner-authorization gates are satisfied and tested.

## Experience design and implementation sequence

The current redesign treats “3D / 4D / 5D” as experience goals, not literal web standards:

- **3D:** photographic hero and image cards use CSS perspective, layered depth, hover tilt, parallax-like transforms and floating overlays. No heavy WebGL scene is loaded; device performance takes priority.
- **4D:** time-based motion and state changes tied to scrolling and user interaction; no forced animation, and reduced-motion preferences are respected.
- **5D:** a user-controlled, context-aware journey: selected pest concern, chosen language and enquiry context shape the next step. No hidden profiling or location tracking.
- **AI:** no live AI diagnosis, image analysis or chatbot is claimed or called in this static preview. A later AI assistant may help structure a user's description, but it must remain clearly advisory, avoid treatment diagnosis, and run only after backend, privacy, security and owner approvals.

The build order is: (1) fast, accessible mobile foundation; (2) problem discovery and enquiry journey; (3) owner-approved service and location data; (4) backend and owner-only administration; (5) privacy-approved AI assistance and integrations only if explicitly approved; (6) device/browser performance and release QA.

Performance acceptance will include mobile and desktop measurements for LCP, INP and CLS, targeting Google's “good” thresholds (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1) rather than adding heavy visual effects at the expense of usability.


## Multi-page visual website preview

The private preview now contains nine HTML pages: Home, Services, Residential, Commercial & Industrial, Termite Information, Common Household Pests, Rodent & Pipeline Pest Concerns, Pest Library, and Contact. The eight supporting pages share a cinematic responsive visual system with photo-led hero scenes, perspective grid overlays, animated entrance transitions, depth cards, and pointer tilt on supported desktop devices. Reduced-motion preferences are respected.

Service images are illustrative stock references sourced from Pexels (free-to-use license; source URLs are in `assets/images/services/SOURCES.md`). They are not BI-BUGS staff or completed customer jobs. Service availability, methods, coverage and claims remain owner-approval gated. The contact page must remain preview-only until its approved backend, privacy and email workflow is implemented.

The service pages also use progressive scroll reveals, subtle pointer-driven hero parallax, a floating brand seal, and perspective card tilt on capable desktop pointers. These effects are disabled or simplified for reduced-motion preferences and touch-first devices; the visual content remains available without animation.

## Deploy the current static website to Render

This repository includes a root-level `render.yaml` Blueprint for the existing multi-page frontend. It configures a Render Static Site using `frontend/` as the root directory and publishes the directory as-is; no framework build or server process is required. The Blueprint adds basic browser security headers and deploys commits from `main` when the service is connected.

To create the public preview, sign in to Render, choose **New → Blueprint**, connect the `groupargals-singh/BI-BUGS-EMPIRE-OS-X-2.0` GitHub repository, select `main`, review the `bi-bugs-empire-os-x-2-0` Static Site configuration, and create the service. Render will provide the public `onrender.com` URL after a successful deployment. The repository change alone does not create a Render service or publish the site.

This is only a static public preview. The enquiry form remains non-submitting and does not store or transmit customer information. No backend, database, owner admin, email delivery, domain, or live customer-data processing is deployed or authorized by this configuration. Do not enter real customer information.

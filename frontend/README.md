# BI-BUGS website frontend — Release 1 static preview

A dependency-free, mobile-first public website prototype for BI-BUGS Pest Control Services Pvt Ltd. The current implementation includes Services (approval-gated catalogue state), Contact/enquiry, Business Address, and Previous Work.

## Run locally

From the repository root:

```bash
python -m http.server 8080 --directory frontend
```

Open `http://127.0.0.1:8080` on the development device/browser.

## Implemented in the static preview

- Responsive editorial-style design with a custom CSS shield/house illustration; no unapproved logo, certification, ratings, testimonials, service claims, or stock imagery.
- Hindi and English content switcher; language choice is in-memory only and is not persisted. Accessible labels and field placeholders switch with the selected language.
- Accessible mobile navigation with Escape-to-close and focus return, skip link, semantic landmarks, visible keyboard focus, and reduced-motion support.
- Owner-supplied phone numbers, official email, and Morena business address.
- Enquiry form interface with the approved field categories and bilingual pest-problem choices with stable language-independent option values, including pipeline/drain/sewer issues; optional manual service-address and postal-PIN fields provide a fallback while the unverified locality selectors remain disabled.
- The form is preview-only: name length and Indian 10-digit mobile formats (optional +91 and common separators) are validated in the browser, but submission is prevented; no network request, browser storage, email, or customer-data persistence occurs.
- State and location hierarchy controls remain disabled until authoritative source coverage, Ward data, licensing, privacy, and security gates are met.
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

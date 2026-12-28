# BI-BUGS EMPIRE OS-X 2.0
# MASTER SPECIFICATION — 32
# WEBSITE DISCOVERY AND OWNER INPUT WORKBOOK

**Specification ID:** BBEOSX-MS-32
**Specification status:** OWNER-ACCEPTED RELEASE-1 DEFAULT BASELINE — DETAILED REQUIREMENTS DEFERRED
**Implementation status:** PARTIAL — static frontend foundation exists; customer/business workflows are not implemented
**Testing status:** SOURCE-GATE AND SERVICE-CATALOGUE STRICT VALIDATION PASS; frontend/project-control test evidence recorded in `99_PROJECT_PROGRESS.md`
**Production status:** NOT VERIFIED
**Authority:** Master Specification
**Parent:** `00_MASTER_INDEX.md`
**Related:** `31_WEBSITE_REQUIREMENTS.md`, `17_UI_UX_SYSTEM.md`, `20_FEATURE_REGISTRY.md`, `21_MODULE_REGISTRY.md`, `22_API_REGISTRY.md`, `23_DATABASE_REGISTRY.md`, `30_ROADMAP_20_YEARS.md`, `99_PROJECT_PROGRESS.md`
**Controlling decisions:** `DEC-BBE-001`, `DEC-BBE-002`

---

## 1. Purpose and use

This workbook converts the unknowns in Specification 31 into a traceable owner-review checklist. It is a capture aid, not an approval of any proposed feature or business fact.

For every item, record one of:
- `UNKNOWN` — no reliable information supplied.
- `OWNER_INPUT_RECEIVED` — information supplied but not yet verified/reviewed.
- `APPROVED` — explicitly accepted by the BI-BUGS project owner.
- `SOURCE_CONFIRMED — DISPLAY APPROVAL PENDING` — a company identity fact is supported by the canonical project record, but its exact public-facing presentation is not yet owner-approved.
- `DEFERRED` — intentionally excluded from the first release.
- `NOT_APPLICABLE` — owner confirms it does not apply.

Do not fill blank values with guesses. Keep evidence/source and approval date beside every accepted business fact. Do not put passwords, API keys, payment secrets, or other credentials in this workbook or Git.

## 2. First blocking decision — existing website or new build

| Field | Current value | Required evidence/action |
|---|---|---|
| Official website URL | NO OFFICIAL WEBSITE — OWNER CONFIRMED | Owner explicitly directed a new official website build from scratch; no existing official site is to be used as the source. |
| Website ownership | NOT APPLICABLE — NO OFFICIAL WEBSITE | No existing official website/domain is being claimed or migrated. |
| Delivery path | OWNER APPROVED — NEW_WEBSITE_BUILD | New BI-BUGS official website build from scratch. |
| Existing hosting/CMS/source access | NOT APPLICABLE — NEW_BUILD | Hosting/CMS selection remains a separate open decision. |
| Current website status | NO OFFICIAL WEBSITE — OWNER CONFIRMED | Recorded from the owner's explicit decision; no external domain ownership is inferred. |
| Owner decision evidence | Project owner (user confirmation in ChatGPT conversation); 2026-11-17; explicit instruction: “BI-BUGS के लिए नई official website शुरू से बनानी है।” | Non-secret owner decision evidence; no credentials recorded. |

**Gate WDG-01:** The existing-site versus new-build decision is resolved as NEW WEBSITE BUILD. Do not register/connect a domain, change DNS, select paid hosting, or publish to production until the domain, provider, ownership, budget, and release authority are separately approved.

For automated validation, use exactly one of these owner-controlled decision patterns:
- Existing site: `Official website URL` is the exact `https://` URL; `Website ownership` is `OWNER VERIFIED`; `Delivery path` is one of `OWNER APPROVED — EXISTING_SITE_AUDIT`, `OWNER APPROVED — MIGRATION`, or `OWNER APPROVED — REDESIGN`.
- New site: `Official website URL` is `NO OFFICIAL WEBSITE — OWNER CONFIRMED`; `Website ownership` is `NOT APPLICABLE — NO OFFICIAL WEBSITE`; `Delivery path` is `OWNER APPROVED — NEW_WEBSITE_BUILD`.
- `Owner decision evidence` must identify the approver, date, and non-secret evidence/reference. Do not enter credentials.

Run `python scripts/validate_website_source_gate.py` for a status report or add `--strict` to make an unresolved source decision fail a gate check. A PASS resolves only the source decision; it does not approve the full sitemap, content, customer journey, privacy, security, acceptance tests, or production release.

## 3. Company identity and brand

| Input | Owner value | Status | Evidence / notes |
|---|---|---|---|
| Exact legal/business identity on project record | BI-BUGS Pest Control Services Pvt Ltd | SOURCE_CONFIRMED — DISPLAY APPROVAL PENDING | Matches confirmed project identity WREQ-C-001 in `31_WEBSITE_REQUIREMENTS.md`; owner must still confirm exact public display wording before publication. |
| Approved logo file/source |  | UNKNOWN |  |
| Brand colours |  | UNKNOWN |  |
| Typography/font preference |  | UNKNOWN |  |
| Approved photos/videos |  | UNKNOWN |  |
| Brand/design reference sites |  | UNKNOWN |  |
| Languages required (e.g. English/Hindi) |  | UNKNOWN |  |
| Tone and writing style |  | UNKNOWN |  |

Do not create or publish an unapproved logo, certification, testimonial, guarantee, or brand claim.

## 4. Comprehensive pest-control service catalogue — owner-directed candidate scope

**Owner direction received 2026-11-21:** “Jo jo pest control service hoti h sab dalo isme” — include the broad range of pest-control services in the BI-BUGS website catalogue, including spray/application methods and pipeline/infrastructure pest management. The catalogue below is the comprehensive planning taxonomy requested by the owner. It is **not** evidence that BI-BUGS currently performs every listed treatment, holds every required licence, or approves every public claim. Each service remains `CANDIDATE — PROVIDER CAPABILITY / OWNER PUBLICATION CHECK REQUIRED` until BI-BUGS confirms availability, delivery method, geographic coverage, safety controls, and publishable wording. Do not show an unverified candidate as an active bookable service.

### 4.1 Residential and general pest management

| Catalogue ID | Candidate service | Pest / scope | Publication status | Delivery model | Provider evidence | Confirmed coverage | Compliance & safety review | Owner service approval | Public content approval | Website publish status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WDS-001 | General Pest Control | General household pest inspection and control | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-002 | Cockroach Control | Cockroaches | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-003 | Ant Control | Ants and ant colonies | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-004 | Bed Bug Control | Bed bugs | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-005 | Rat and Mouse Control | Rats and mice | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-006 | Mosquito Control | Mosquitoes and breeding-site management | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-007 | Housefly and Other Fly Control | Houseflies and nuisance flies | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-008 | Lizard Management | Lizards/geckos; humane exclusion where lawful | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-009 | Spider Control | Common nuisance spiders | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-010 | Silverfish Control | Silverfish | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-011 | Flea Control | Fleas | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-012 | Tick Control | Ticks | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-013 | Moth Control | Clothes and pantry moths | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-014 | Carpet Beetle Control | Carpet beetles and fabric pests | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-015 | Centipede and Millipede Management | Occasional crawling pests | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-016 | Silverfish and Booklice Management | Moisture-associated nuisance pests | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-017 | Wasp Management | Wasps and nests, specialist handling only | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-018 | Bee Management / Relocation Referral | Bees; safe relocation through qualified specialists where applicable | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |

### 4.2 Termite, wood and structural pest treatments

| Catalogue ID | Candidate service | Pest / scope | Publication status | Delivery model | Provider evidence | Confirmed coverage | Compliance & safety review | Owner service approval | Public content approval | Website publish status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WDS-019 | Termite Control | Termite inspection and treatment | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-020 | Pre-Construction Anti-Termite Treatment | Pre-construction soil treatment, subject to applicable standards | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-021 | Post-Construction Anti-Termite Treatment | Treatment for existing buildings | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-022 | Wood Borer Control | Wood-boring insects | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-023 | Furniture Pest Treatment | Pest treatment for affected furniture | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-024 | Structural Pest Inspection | Building and structural pest assessment | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |

### 4.3 Commercial, industrial and institutional programmes

| Catalogue ID | Candidate service | Customer/site type | Publication status | Delivery model | Provider evidence | Confirmed coverage | Compliance & safety review | Owner service approval | Public content approval | Website publish status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WDS-025 | Office Pest Management | Offices and business premises | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-026 | Retail and Shop Pest Management | Shops, showrooms and retail stores | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-027 | Hotel and Hospitality Pest Management | Hotels, guest houses and hospitality | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-028 | Restaurant and Food-Service Pest Management | Restaurants, cafes and food-service areas | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-029 | Commercial Kitchen Pest Management | Commercial kitchens | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-030 | Hospital and Healthcare Pest Management | Healthcare premises, subject to strict site protocols | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-031 | School and Educational Premises Pest Management | Schools, colleges and campuses | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-032 | Factory and Manufacturing Pest Management | Industrial premises | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-033 | Warehouse and Godown Pest Management | Warehouses and storage facilities, EXCLUDING fertilizer/khad-bhandar shops, fertilizer godowns and fertilizer-stock treatment | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-034 | Food Processing Facility Pest Management | Food production/processing facilities | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-035 | Pharmaceutical Facility Pest Management | Pharmaceutical premises, subject to site qualification | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-036 | Cold Storage Pest Management | Cold storage facilities | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-037 | Logistics and Transport Facility Pest Management | Logistics hubs and transport premises | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-038 | Mall and Shopping Complex Pest Management | Common and commercial areas | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-039 | Cinema and Entertainment Venue Pest Management | Entertainment premises | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-040 | Residential Society / Apartment Pest Management | Common areas and approved residences | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |

### 4.4 Rodent, flying pest, bird and vector management

| Catalogue ID | Candidate service | Pest / scope | Publication status | Delivery model | Provider evidence | Confirmed coverage | Compliance & safety review | Owner service approval | Public content approval | Website publish status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WDS-041 | Integrated Rodent Management | Rodent inspection, proofing and control | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-042 | Rodent Proofing and Entry-Point Sealing | Exclusion and proofing work | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-043 | Mosquito and Vector Management | Mosquito/vector monitoring and control | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-044 | Fly Management Programme | Fly monitoring and source reduction | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-045 | Bird Proofing and Deterrent Installation | Lawful exclusion/deterrent systems | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-046 | Pigeon Management | Humane, lawful pigeon exclusion and deterrence | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |

### 4.5 Stored-product, grain, fabric and agricultural-adjacent pest management

| Catalogue ID | Candidate service | Pest / scope | Publication status | Delivery model | Provider evidence | Confirmed coverage | Compliance & safety review | Owner service approval | Public content approval | Website publish status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WDS-047 | Stored Grain Pest Management | Insects affecting stored grain | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-048 | Stored-Product Pest Management | Pantry and stored-commodity pests | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-049 | Warehouse Commodity Pest Inspection | Eligible stored goods and commodity inspection; EXCLUDES fertilizer/khad-bhandar stock and fertilizer godowns | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-050 | Textile and Fabric Pest Management | Fabric/textile pests | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-051 | Lawn and Garden Pest Management | Garden/landscape pests, within lawful scope | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |

### 4.6 Specialist and controlled treatments

| Catalogue ID | Candidate service | Scope / prerequisite | Publication status | Delivery model | Provider evidence | Confirmed coverage | Compliance & safety review | Owner service approval | Public content approval | Website publish status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WDS-052 | Fumigation Services | Only where trained, licensed/authorized and site requirements are met | CANDIDATE — SPECIALIST / COMPLIANCE CHECK | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-053 | Container Fumigation | Qualified container fumigation only | CANDIDATE — SPECIALIST / COMPLIANCE CHECK | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-054 | Warehouse / Commodity Fumigation | Qualified eligible facility/commodity fumigation only; EXCLUDES fertilizer/khad-bhandar premises and fertilizer stock | CANDIDATE — SPECIALIST / COMPLIANCE CHECK | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-055 | Bee / Wasp Nest Specialist Response | Qualified specialist handling; no unsafe DIY instructions | CANDIDATE — SPECIALIST CHECK | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-056 | Snake Sighting Referral / Rescue Coordination | Referral to authorized wildlife rescuers only; not routine pest extermination | CANDIDATE — REFERRAL ONLY / VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-057 | Weed Management | Separate vegetation-control service; include only if BI-BUGS confirms scope | CANDIDATE — ADJACENT SERVICE / VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |

### 4.7 Inspection, prevention and ongoing service programmes

| Catalogue ID | Candidate service | Scope | Publication status | Delivery model | Provider evidence | Confirmed coverage | Compliance & safety review | Owner service approval | Public content approval | Website publish status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WDS-058 | Pest Inspection and Survey | Site inspection and findings | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-059 | Pest Identification and Assessment | Identification and risk assessment | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-060 | Integrated Pest Management (IPM) | Monitoring, prevention and targeted control programme | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-061 | Preventive Pest Management | Preventive site programme | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-062 | Pest Monitoring and Reporting | Monitoring records and reports | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-063 | Annual Maintenance Contract (AMC) | Scheduled pest-management programme | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-064 | Scheduled / Periodic Pest Control | Recurring service visits | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-065 | Emergency Pest-Control Response | Only with confirmed service hours and response policy | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-066 | Follow-up Inspection and Treatment Review | Post-treatment review, subject to policy | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-067 | Site-Specific Pest Management Plan | Documented plan for a customer/site | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |

### 4.8 Separate allied services — not automatically classified as pest control

| Catalogue ID | Candidate service | Boundary | Publication status | Delivery model | Provider evidence | Confirmed coverage | Compliance & safety review | Owner service approval | Public content approval | Website publish status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WDS-068 | Disinfection | Separate hygiene service; approved method and claims required | ALLIED SERVICE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-069 | Sanitization | Separate hygiene service; define exact scope and claims | ALLIED SERVICE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-070 | Water Tank Cleaning | Separate facility-cleaning service; not pest control | ALLIED SERVICE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-071 | Drain / Sewer Cleaning or Treatment | Separate specialist service; distinguish pest treatment from cleaning | ALLIED SERVICE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |

### 4.9 Spray, application and treatment-method catalogue

The following entries describe distinct service/application categories. The selected method must be appropriate to the target pest, site, product label, environmental conditions and applicable law. A method name is not permission to use a pesticide or a claim that BI-BUGS owns the equipment or offers the treatment.

| Catalogue ID | Candidate service | Pest / scope | Publication status | Delivery model | Provider evidence | Confirmed coverage | Compliance & safety review | Owner service approval | Public content approval | Website publish status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WDS-072 | General Pest-Control Spray Application | Professional spray application category; exact target pest and approved product/method must be specified | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-073 | Residual Surface Spray Treatment | Residual treatment on eligible surfaces only, following product label and site controls | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-074 | Space Spray Treatment | Space/aerosol treatment for eligible target pests and sites | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-075 | Crack-and-Crevice Treatment | Targeted treatment of suitable cracks, crevices and harbourage points | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-076 | Spot Treatment | Localised treatment of confirmed pest activity | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-077 | Perimeter Pest-Control Treatment | External building perimeter treatment where permitted | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-078 | Indoor Pest-Control Treatment | Indoor treatment selected for the identified pest and site risk | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-079 | Outdoor Pest-Control Treatment | Outdoor treatment selected for the identified pest and environmental conditions | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-080 | ULV (Ultra-Low-Volume) Treatment | Specialist aerosol application by trained personnel where appropriate | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-081 | Thermal Fogging Treatment | Specialist thermal fogging where lawful, suitable and approved | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-082 | Cold Fogging Treatment | Specialist cold-fog application where lawful, suitable and approved | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-083 | Mosquito Larviciding Service | Larval-source management using approved methods at eligible sites | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-084 | Adult Mosquito Control Treatment | Adult mosquito control as part of an integrated vector-management plan | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-085 | Insect Gel-Bait Treatment | Targeted gel-bait programme for suitable crawling pests | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-086 | Insecticidal Dust Treatment | Specialist dust application in suitable inaccessible/void locations | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-087 | Granular Bait Treatment | Approved granular bait treatment for eligible target pests and sites | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-088 | Rodent Bait-Station Programme | Secured, labelled and monitored rodent bait stations where appropriate | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-089 | Pest Trapping and Capture Programme | Appropriate non-chemical or approved trapping and monitoring | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-090 | Pest Monitoring Device Installation | Installation and servicing of suitable insect/rodent monitoring devices | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-091 | Bed-Bug Heat Treatment | Professional heat treatment subject to equipment and site capability | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-092 | Steam-Based Pest Treatment | Professional steam treatment for suitable pests and surfaces | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-093 | Targeted Non-Chemical Pest Treatment | Physical, exclusion or other non-chemical controls selected for the pest | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |

### 4.10 Pipeline, drainage, duct and infrastructure pest management

Pipeline-related work is included as a distinct service family because pests may enter, breed or shelter around drainage lines, sewer access points, utility ducts, cable trenches, pipe racks, pump rooms and service voids. These entries cover inspection, monitoring, proofing and suitable pest management around infrastructure. They do **not** authorize opening confined spaces, entering live pipelines, applying chemicals into potable-water systems, or working on energized/pressurized infrastructure. Any confined-space, sewer, industrial or utility work requires the relevant competent personnel, permits, isolation and site safety controls.

| Catalogue ID | Candidate service | Pest / scope | Publication status | Delivery model | Provider evidence | Confirmed coverage | Compliance & safety review | Owner service approval | Public content approval | Website publish status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WDS-094 | Pipeline and Pipe-Network Pest Inspection | Inspection of accessible pipeline corridors, pipe supports and associated spaces for pest activity | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-095 | Drainage Pipeline Pest Management | Pest inspection, source reduction and suitable treatment around drainage pipelines | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-096 | Sewer-Line Pest Management | Pest management around sewer lines and associated access points; specialist sanitation controls apply | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-097 | Stormwater and Rainwater Drain Pest Management | Mosquito and nuisance-pest source management around stormwater/rainwater drains | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-098 | Underground Utility-Duct Pest Management | Pest monitoring and exclusion in accessible underground utility ducts | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-099 | Cable-Conduit and Cable-Trench Pest Management | Rodent/insect monitoring and proofing around cable conduits and trenches | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-100 | HVAC Duct Pest Inspection and Exclusion | Inspection and suitable exclusion/cleaning referral for HVAC ducts; no unapproved chemical application in air systems | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-101 | External Water-Pipeline Corridor Pest Proofing | Pest exclusion and monitoring around external water-pipeline corridors; no treatment of drinking water | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-102 | Industrial Process-Pipeline Pest Inspection | Inspection of accessible external process-pipeline structures and surrounding spaces | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-103 | Pipe-Rack Pest Management | Pest monitoring and exclusion around industrial pipe racks and supports | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-104 | Manhole and Inspection-Chamber Pest Management | Pest inspection and source management at manholes and inspection chambers by qualified personnel | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-105 | Pump-Room and Valve-Chamber Pest Management | Pest inspection, monitoring and exclusion in pump/valve rooms and chambers | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-106 | Subfloor and Crawlspace Pest Management | Inspection, monitoring and suitable pest control in accessible subfloor voids | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-107 | False-Ceiling and Service-Void Pest Management | Pest inspection and suitable treatment/exclusion in accessible service voids | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-108 | Pipeline-Corridor Rodent Proofing | Rodent entry-point identification and suitable proofing along pipeline corridors | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-109 | Pipeline and Drain Insect-Breeding Source Reduction | Identification and lawful source reduction of standing-water breeding sites around pipelines/drains | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-110 | Bird-Nesting Prevention on Pipe Racks and Structures | Lawful bird exclusion/deterrence on pipe racks and associated structures | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-111 | Pipeline and Utility-Corridor Integrated Pest Management | Site-specific monitoring, exclusion, source reduction and approved control programme | CANDIDATE — VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-112 | Pipeline Exterior Spray and Barrier Treatment | Label-compliant exterior treatment around eligible pipeline structures/corridors; never infer permission to treat the pipe contents | CANDIDATE — SPECIALIST / VERIFY | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |
| WDS-113 | Isolated Non-Potable Drain/Pipeline Interior Pest Treatment | Specialist treatment only for drained, isolated, non-potable lines with site authorization and qualified review; drinking-water systems excluded | CANDIDATE — SPECIALIST / COMPLIANCE CHECK | UNKNOWN | NOT PROVIDED | UNKNOWN | PENDING | PENDING | PENDING | BLOCKED |

### 4.11 Catalogue classification notes

**Owner-confirmed exclusion — fertilizer / khad bhandar:** Fertilizer shops, fertilizer stores/khad bhandars, fertilizer godowns, fertilizer stock/commodity pest treatment, inspection and fumigation are excluded from the BI-BUGS service catalogue. This exclusion is explicit in DEC-BBE-008. Generic warehouse/godown, stored-grain, food-commodity and other eligible storage pest-control candidates remain in the catalogue only for non-fertilizer premises/commodities and remain individually approval-gated. No fertilizer-store service may be inferred from generic warehouse wording.

- Spray/fogging/gel/dust/bait/heat/steam entries are treatment-method categories and may overlap with pest-specific services; use one clear customer-facing service page with method details only when verified.
- Pipeline, sewer, drain, HVAC, utility-duct and industrial infrastructure entries are specialist site categories. They are not a promise of civil, plumbing, sewer-cleaning, confined-space or industrial maintenance work.
- Do not apply pesticides inside drinking-water pipelines, food/water streams or HVAC air-distribution systems unless a specifically lawful, approved and technically suitable method is established by qualified review.
- Wildlife, protected species, bird deterrence, snake rescue and fumigation remain specialist/referral/compliance-gated.


**Catalogue total:** 113 candidate entries (71 original entries plus 42 additions) across pest-specific control, spray/application methods, pipeline and infrastructure pest management, specialist treatments, inspection/programmes and separately labelled allied services. This is a discovery catalogue, not a statement that BI-BUGS currently offers every candidate service.

**Owner-approved catalogue direction:** Include a broad, comprehensive pest-control service catalogue rather than limiting the website to a few common pests. The expanded 113-entry catalogue includes 42 additional spray/application and pipeline/infrastructure candidates. The owner has explicitly excluded fertilizer/khad-bhandar shops, fertilizer godowns and fertilizer-stock treatments (DEC-BBE-008). The owner has not yet confirmed individual delivery capability, partner/referral status, service coverage or publishable descriptions/claims for the remaining candidates.

Additional verification required before an entry becomes publishable:
- BI-BUGS capability: in-house / approved partner / referral / not offered.
- Target customer/site segments and actual operating coverage.
- Treatment method, qualifications, applicable licences/permissions and safety controls.
- Approved customer-facing description, preparation/re-entry guidance and limitations.
- Claims, warranties, efficacy statements, certifications and logos supported by evidence.
- Services explicitly excluded from the public catalogue.

**Content rule:** Do not publish efficacy guarantees, health/safety claims, pesticide instructions, licence claims, certification logos, or service availability without approved evidence and appropriate review. Never provide unsafe chemical-use or wildlife-handling instructions to customers.

### 4.9 Service-by-service approval gate and field definitions

The seven control columns added to every WDS row are the working approval record. Defaults are intentionally blocking and must not be changed by an assistant or developer without explicit owner evidence.

| Field | Allowed values / evidence rule |
|---|---|
| Delivery model | `IN_HOUSE`, `APPROVED_PARTNER`, `REFERRAL_ONLY`, `NOT_OFFERED`, or `UNKNOWN` |
| Provider evidence | Non-secret reference to capability evidence/partner approval; `NOT PROVIDED` keeps the item blocked |
| Confirmed coverage | Owner-confirmed cities/areas/site types or `UNKNOWN` |
| Compliance & safety review | `PENDING` or `APPROVED` with qualified reviewer/evidence recorded outside public claims |
| Owner service approval | `PENDING` or `APPROVED` for the exact service and delivery model |
| Public content approval | `PENDING` or `APPROVED` for exact customer-facing description, limitations and claims |
| Website publish status | `BLOCKED` by default; `APPROVED_FOR_PUBLICATION` only after every required gate is satisfied |

**Publication rule:** An item may become `APPROVED_FOR_PUBLICATION` only when delivery model is `IN_HOUSE`, `APPROVED_PARTNER`, or `REFERRAL_ONLY`; provider evidence is supplied; coverage is confirmed; compliance/safety review is `APPROVED`; owner service approval is `APPROVED`; and exact public content approval is `APPROVED`. `NOT_OFFERED` entries must remain `BLOCKED`. Referral-only entries must be clearly labelled as referral/coordination, never as an in-house treatment. Specialist fumigation and wildlife-related entries require additional applicable qualifications/permissions.

Run `python scripts/validate_service_catalogue.py` to verify catalogue IDs, complete approval columns, safe defaults and publication-gate consistency. A validator PASS confirms the register is structurally safe; it does not approve any service.

## 5. Service geography and contact channels

| Input | Owner value | Status | Evidence / notes |
|---|---|---|---|
| Geographic selection — India | All Indian states/UTs and all cities must be available as selectable/searchable locations | OWNER APPROVED — SELECTION SCOPE ONLY | Owner instruction received 2026-11-23; this is not confirmation of active service coverage in every location |
| Geographic selection — International | Separate `International / World` option with a selectable country list | OWNER APPROVED — SELECTION SCOPE ONLY | Owner instruction received 2026-11-23; country selection is for enquiry/location capture, not a claim of overseas operations |
| Primary operating city/region | Morena, Madhya Pradesh | OWNER PROVIDED | Owner instruction 2026-11-23; confirmed with the head-office postal address below |
| Owner-declared active geographic areas | Madhya Pradesh: Chambal, Gwalior, Bhopal and Indore divisions, with all districts under each division selected (21 districts total). Rajasthan: Jaipur, Jaisalmer and Dholpur district. Uttar Pradesh: Agra. | OWNER APPROVED — AREA SELECTION; ADMINISTRATIVE MAPPING RECORDED | Owner instruction 2026-11-23; the four MP divisions and their districts are listed in Specification 31 Section 23. Dholpur added as a Rajasthan district. Earlier ambiguous strings `Sambhav` and `Bolpur` are not treated as additional selections because the owner has now specified the exact selected administrative areas. |
| Other India locations | INACTIVE / NOT CURRENTLY DECLARED ACTIVE | OWNER DIRECTED | Keep selectable/searchable but inactive until owner activates them later |
| International locations | INACTIVE / NOT CURRENTLY DECLARED ACTIVE | OWNER DIRECTED | Keep countries selectable/searchable but inactive until owner activates them later |
| Official business address (if to publish) | Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001 | OWNER PROVIDED — ADDRESS TEXT CAPTURED | Owner instruction 2026-11-23. Preserve supplied locality wording; no latitude/longitude or map pin supplied. Confirm final public formatting before launch if needed. |
| Public phone number | 7049967806; 7869120139 | OWNER PROVIDED FOR PUBLIC CONTACT | Owner instruction 2026-11-23; phone display approved; WhatsApp capability not separately approved |
| Public email address | bibugspest24@gmail.com | OWNER PROVIDED FOR PUBLIC CONTACT | Owner instruction 2026-11-23 |
| Business hours |  | UNKNOWN |  |
| Emergency/urgent enquiry policy |  | UNKNOWN |  |
| Social profile URLs |  | UNKNOWN |  |

Only publish contact details explicitly approved for public display.

## 6. First-release customer journey decision

Select and approve the required customer action; do not assume that all are needed.

| Capability | Owner decision | Status | Notes |
|---|---|---|---|
| General contact enquiry | Website enquiry form in addition to phone/email contact | OWNER APPROVED — FORM PRESENCE ONLY (DEC-BBE-007) | Field inventory and requiredness are owner-approved; detailed validation, privacy, secure processing and handling workflow remain gated under OI-05/OI-06. |
| Service-specific enquiry |  | UNKNOWN |  |
| Request a quote/callback |  | UNKNOWN |  |
| Direct appointment booking |  | UNKNOWN |  |
| Online payment/deposit |  | UNKNOWN |  |
| Customer account/login |  | UNKNOWN |  |
| WhatsApp/call/email handoff |  | UNKNOWN |  |

For each approved form, specify:
- Exact field labels and which fields are required.
- Whether customer name, phone, email, address, property type, pest type, preferred date/time, photos, or free-text notes are required.
- File upload rules and size/type limits, if any.
- Consent text, privacy notice, retention period, and withdrawal/contact route.
- Validation, duplicate-submission handling, confirmation message, and response-time promise.
- Which fields must never be collected.

The existence of a first-release enquiry form is owner-approved by DEC-BBE-007. DEC-BBE-009 resolves enquiry authority: the project owner alone handles enquiries and bibugspest24@gmail.com is the sole designated destination. Field-level, privacy, secure delivery, notification mechanics and response details remain subject to OI-05 and implementation verification. DEC-BBE-010 records the owner preference to retain enquiry records long-term without automatic time-based deletion; legal/customer-rights exceptions, data minimization, security and review/archive controls still apply. The form must not collect or transmit personal data before those gates are complete.

## 7. Staff enquiry handling

| Workflow question | Owner answer | Status |
|---|---|---|
| Which staff roles can view enquiries? | Sole project owner/founder only; no other staff roles or accounts | RESOLVED — DEC-BBE-009 |
| Who receives new-enquiry notifications? |  | UNKNOWN |
| Who assigns enquiries? |  | UNKNOWN |
| Allowed enquiry statuses and transitions |  | UNKNOWN |
| Who can edit, export, close, or delete records? |  | UNKNOWN |
| Required internal notes/audit history |  | UNKNOWN |
| Escalation and response-time rules |  | UNKNOWN |
| Staff authentication method and account lifecycle |  | UNKNOWN |

Apply least privilege. No staff account, permission, notification recipient, or workflow is assumed by this workbook.

## 8. Owner-approved first-release sitemap — DEC-BBE-011

Only three public content areas are approved: Contact (including the previously approved enquiry-form presence, subject to privacy/security gates); the owner-supplied business address; and Previous Work / Work Record containing only genuine completed work supported by owner-provided evidence and approved for publication. Do not add separate Home, About, Services, Service Areas, industry, FAQ or staff pages unless the owner changes scope. Never invent work examples or publish customer-identifying material without permission.

## 9. Design, accessibility, and language

Owner review required for:
- Mobile-first layout and supported device/browser expectations.
- Brand/design references and visual direction.
- English/Hindi or other language requirements and translation approver.
- Accessibility expectations, keyboard/screen-reader behavior, contrast and text sizing.
- Image permissions, copyright/usage rights, and alt text.
- Performance expectations for typical mobile networks.

Values/targets remain UNKNOWN until reviewed. Do not invent a compliance certification or claim conformance without testing.

## 10. Technical and operational decisions

| Decision | Current status | Owner-approved choice / evidence |
|---|---|---|
| Domain registrar/DNS | UNKNOWN |  |
| Hosting/provider | UNKNOWN |  |
| Existing CMS/framework | UNKNOWN |  |
| Preferred hosting region/data residency | UNKNOWN |  |
| Analytics/consent requirements | UNKNOWN |  |
| Messaging/map/payment integrations | UNKNOWN |  |
| Backup and restore objectives | UNKNOWN |  |
| Monitoring and incident contact | UNKNOWN |  |
| Release approval owner | UNKNOWN |  |

Do not request or store passwords, private keys, API tokens, payment credentials, or recovery codes. Use scoped access grants or secure secret-management channels outside Git.

## 11. First release acceptance gate

The source route is already RESOLVED by accepted decision DEC-BBE-002 (new official website build). The first release cannot be approved until the owner has accepted:
1. Production domain/registrar/DNS and hosting/provider decisions, with ownership, budget, and release authority. An existing-site migration assessment is not applicable to the approved new-build route.
2. Sitemap and page-level content sources.
3. Service catalogue and publishable claims.
4. Public contact details and service geography.
5. Exact first-release customer action and form schema.
6. Consent/privacy/retention requirements.
7. Staff roles and enquiry handling.
8. Responsive design, accessibility, and language expectations.
9. Hosting/domain, security, backup, monitoring, and release ownership.
10. Measurable acceptance tests and explicit exclusions.

## 12. Requirements traceability and change control

Every approved item must be transferred to Specification 31 as a stable requirement ID (`WREQ-...`) and linked to the relevant feature/module/API/data/test records. The workbook is not itself the sole source of truth once an item is approved.

Any material scope change requires impact review and, where appropriate, a new decision linked to `DEC-BBE-001`. Preserve old values and decision history; do not erase rejected/deferred ideas.

## 13. Current audit status — reconciled 2026-11-18

- Repository implementation inventory: a static responsive frontend shell exists in `frontend/` (`index.html`, CSS, and JavaScript). Backend, database, deployment, cloud, mobile, hardware, and AI product implementation remain unverified/not started; project-control scripts and tests are not product features.
- Repository brand/design assets: no approved company brand assets were found in the audited file types; the frontend palette is a temporary prototype.
- Official website source decision: OWNER CONFIRMED — NEW WEBSITE FROM SCRATCH (DEC-BBE-002).
- Existing website/domain: no external website or domain is being asserted or selected as the official source for this project.
- Approved service catalogue/contact details/sitemap: NOT FOUND in the inspected repository; owner approval remains required.
- Implementation: PARTIAL — static frontend foundation only; no customer/business workflow is implemented.
- Testing: frontend shell tests and project-control tests have passed locally; this is not end-to-end product acceptance.
- Production: NOT VERIFIED — no domain, hosting, deployment, or production evidence.

The new-build route is an owner decision. It does not prove that no external site or business records exist, and it does not approve domain, hosting, content, customer workflows, privacy, or production release. Earlier zero-source inventory statements are historical snapshots from before the frontend foundation was created; they are not current status.

## 14. Next action and owner gate

**WDG-01 source decision: RESOLVED — NEW WEBSITE BUILD.** The owner explicitly confirmed on 2026-11-17 that BI-BUGS needs a new official website built from scratch. The decision evidence is recorded in the table above and validated by `scripts/validate_website_source_gate.py`.

**Remaining owner inputs:** Capture company identity/brand, approved services and claims, service geography/contact channels, first-release customer action, form/privacy requirements, staff workflow, sitemap, accessibility/language, hosting/domain, and release acceptance progressively. Do not invent these details or request unrelated decisions all at once.

## 15. Workbook review and remaining owner-input gates — 2026-11-19

The workbook was reviewed against Specification 31, DEC-BBE-001/002, UI/UX, Security, Testing, registries, Release Process, and the current repository baseline. The source route is resolved: **NEW WEBSITE BUILD**. All other blank/UNKNOWN entries remain open; a source-gate PASS does not close them.

The following details were unapproved at the time of this historical intake snapshot; current approved decisions and open gates are tracked in Sections 16, 21 and 25: (1) company display identity, logo and brand assets; (2) exact approved pest-control service catalogue and publishable claims; (3) service geography and public contact channels; (4) first-release customer action and any form fields; (5) privacy/consent/retention; (6) staff roles and enquiry handling; (7) sitemap and page-level content; (8) language, design and accessibility targets; (9) domain/DNS/hosting/budget/data-region; and (10) monitoring, backup, incident, release and acceptance ownership.

Owner answers must be recorded with source/evidence and approval date. `OWNER_INPUT_RECEIVED` is not the same as `APPROVED`. Do not request passwords, private keys, API tokens, payment credentials, or recovery codes. Unknowns must not be converted into default assumptions to force completion.

**Review result:** Workbook structure and decision gates reviewed; actual business input remains pending. Documentation may be internally organized, but requirements/design readiness and owner acceptance are blocked until the relevant inputs are supplied.


## 16. Owner input completion register and response protocol — 2026-11-19

This section is the concise working register for completing the open business decisions. It intentionally contains no assumed values. The detailed question tables above remain the source questionnaire. An answer is not approved until the owner confirms it; record evidence/source and approval date.

| Register ID | Decision group | Required owner answer/evidence | Requirement conversion | Current status |
|---|---|---|---|---|
| OI-01 | Public company identity and brand | Exact display/legal wording, approved logo/assets, colours, typography, language, writing tone | WREQ for approved identity/brand/content rules only | PARTIALLY RESOLVED — legal/business identity source-confirmed by WREQ-C-001; public display wording and brand inputs remain OPEN |
| OI-02 | Service catalogue and claims | Comprehensive candidate taxonomy requested; confirm BI-BUGS delivery capability, partner/referral status, exclusions, coverage, treatment descriptions, claims, licences/certifications/safety wording | WREQ for each individually verified and owner-approved service/content/claim | PARTIALLY RESOLVED — owner directed broad catalogue inclusion; individual service availability and publishable claims remain OPEN |
| OI-03 | Service coverage and contact | Selector scope approved; owner selected the Chambal, Gwalior, Bhopal and Indore divisions and all districts in those divisions (21 districts total), plus Rajasthan districts Jaipur, Jaisalmer and Dholpur, and Uttar Pradesh district Agra. Other Indian and international locations remain inactive. Morena head-office address supplied: Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001. No map pin/coordinates supplied. Public phones and email supplied. Business hours/emergency policy still unknown. | WREQ for selector, owner-declared coverage display, public phone/email and supplied head-office address text | PARTIALLY RESOLVED — owner-selected geography, public phone/email and head-office address text are recorded. DEC-BBE-011 defers the separate location selector / Service Areas page from release 1; retain WREQ-GEO-001 as approved future scope only. Map pin/coordinates, hours, emergency policy and any future per-service coverage confirmation remain OPEN |
| OI-04 | Customer journey | First-release customer action; whether enquiry, callback, appointment, payment, account or channel handoff is in scope | WREQ for the owner-selected first-release customer action | PARTIALLY RESOLVED — form presence, six fields and requiredness are approved; DEC-BBE-017 also approves Name 2–80 characters, Indian 10-digit mobile with common +91/space/hyphen formatting and no OTP, optional email syntax validation, optional Message max 2,000, bilingual accessible errors, selectable problem choices and cascading locality direction. Remaining limits, exact normalization/error copy, problem taxonomy/Other behavior, privacy, processing and failure behavior remain gated; callback, booking, payment, account and channel handoff are not approved |
| OI-05 | Customer data and privacy | Exact minimum fields, purpose, notice/consent, retention/deletion, access roles, exports and incident handling for the approved enquiry form | WREQ for approved data-purpose/privacy/retention controls | PARTIALLY RESOLVED — DEC-BBE-010 records long-term retention preference; DEC-BBE-014 approves the six field concepts and DEC-BBE-015 approves field requiredness only. Purpose/lawful basis, privacy notice/consent, minimization, security, processor, review/archive, rights handling and secure processing remain OPEN; real-data collection remains blocked |
| OI-06 | Enquiry ownership and operations | Who receives/views enquiries, authorization, assignment, status transitions, response/escalation, audit history and account lifecycle | WREQ for approved enquiry authority and workflow | PARTIALLY RESOLVED — DEC-BBE-009 confirms the project owner is sole owner/founder and sole authorized enquiry handler; official company email bibugspest24@gmail.com is the sole designated destination. No other staff access or recipient. Detailed status/audit workflow and secure delivery remain subject to OI-05 and implementation gates |
| OI-07 | Sitemap and content | Approved pages, page owner, source material, calls-to-action and legal notices | WREQ for approved sitemap/page/content requirements | PARTIALLY RESOLVED — DEC-BBE-011 limits release 1 to Contact, supplied address and evidence-backed Previous Work / Work Record; exact copy, portfolio evidence/permissions and legal notices remain OPEN |
| OI-08 | Design and accessibility | Approved visual references, mobile requirements, languages, accessibility target and acceptance method | WREQ-UX-001 for high-level visual direction; detailed design criteria remain gated | PARTIALLY RESOLVED — mobile-first direction approved by DEC-BBE-014 and Hindi/English language scope approved by DEC-BBE-016; final copy, layout/navigation, switcher/default behavior, brand assets and measured accessibility criteria remain open |
| OI-09 | Technical and hosting | Domain/DNS owner, hosting preference, budget, data region, framework constraints and integrations | WREQ for approved technical/hosting constraints | OPEN — OWNER INPUT REQUIRED |
| OI-10 | Operations and release | Support owner, monitoring, backups/recovery, incident contact, release approver and rollback authority | WREQ for approved operational/release requirements | OPEN — OWNER INPUT REQUIRED |
| OI-11 | Acceptance | Measurable first-release acceptance criteria and explicit documentation/package approval | Acceptance criteria and explicit package-acceptance evidence; do not create a product feature ID solely for approval | OPEN — OWNER INPUT REQUIRED |

### Response and approval protocol

1. Capture the owner's answer verbatim or attach the owner-provided source; do not silently rewrite it as a stronger claim.
2. Mark it `RECEIVED — NOT APPROVED` until the owner explicitly approves the exact wording/decision.
3. Record approver role, approval date, evidence/source reference, scope, and any expiry/review condition.
4. Convert approved requirements into stable `WREQ-*` entries in Specification 31 with priority, rationale, acceptance criteria, dependencies, risk, and lifecycle state.
5. Link only necessary registry records and tests. Do not create API/database/AI records for unapproved or nonexistent capabilities.
6. Re-run the documentation and traceability audits after the approved inputs are incorporated.

**Requirement conversion rule:** OI-01 through OI-11 do not create product requirements until the owner supplies and explicitly approves the exact decision. Once approved, split combined answers into atomic, testable `WREQ-*` records; record the source, approval date, scope, priority, acceptance criteria, dependencies, risk/privacy impact, and lifecycle. If an item is explicitly deferred or not applicable, record that disposition and rationale instead of creating a requirement.

**Current partial resolutions:** OI-01 legal/business identity is source-confirmed as `BI-BUGS Pest Control Services Pvt Ltd` by existing project fact WREQ-C-001; public display/brand approval remains open. OI-02 records the owner-directed 113-entry candidate catalogue, including spray and pipeline/infrastructure candidates, with fertilizer/khad-bhandar premises and fertilizer-stock treatments explicitly excluded by DEC-BBE-008; individual availability and claims remain unverified. OI-03 now records the all-India and International selector scope, selected MP divisions and their districts, Rajasthan Dholpur addition, earlier Jaipur/Jaisalmer and Agra selections, Morena head-office address text, and owner-provided public phone/email. Map pin/coordinates, business hours and emergency policy remain open. Service-level availability remains subject to each catalogue row approval gate.

**Current resolved decision:** OI-00 — Delivery path: `OWNER APPROVED — NEW_WEBSITE_BUILD` (DEC-BBE-002, 2026-11-17). This does not close OI-01 through OI-11.


## 17. Consolidated low-risk first-release proposal — prepared 2026-11-23; NOT OWNER-APPROVED

To avoid repeatedly reopening the same discovery topics, this section consolidates a conservative proposal for one owner review. These are recommendations only. They do not change any OI status to APPROVED and must not be implemented or published until the owner explicitly accepts or edits them.

| Input group | Proposed first-release baseline | Why this is the conservative option | Approval still required |
|---|---|---|---|
| OI-01 Identity/brand | Use only the source-confirmed business identity as plain text; do not create a logo, certification, guarantee, brand colour system or unsupported claim. | Avoids inventing brand assets or legal claims. | Exact public display wording, logo/assets, colours, fonts, language and tone. |
| OI-02 Services | Keep the remaining 113 candidate entries as internal candidates, subject to the explicit fertilizer/khad-bhandar exclusion. Publish only individually verified and owner-approved entries. Hide or label all others as unavailable/not yet listed; never show all candidates as offered by default. | Prevents false service, licence, safety, partner and coverage claims. | Capability/delivery model, evidence, exclusions, coverage, compliance review and exact content for each published service. |
| OI-03 Geography/contact | Retain the approved India/International selector scope and 25 owner-selected districts. Display only the owner-supplied phone/email/address text after final copy review. Do not display business hours, emergency response, map pin or service availability without evidence. | Separates location selection from actual operational coverage. | Final selector labels/behavior; per-service coverage; hours/emergency policy; address display and map decision. |
| OI-04 Customer journey | Phone/email links plus a website enquiry form. No callback promise, appointment booking, payment, customer account or WhatsApp integration is approved by this decision. | Matches the owner-approved enquiry-form presence while keeping unapproved workflows excluded. | Exact CTA and form fields/requiredness remain to be approved; exclusions require confirmation. |
| OI-05 Privacy/data | An enquiry form is in the approved first-release scope, but do not collect/transmit personal data until minimum fields, purpose, notice/consent, retention/deletion, storage/delivery, access controls and security are approved and tested. No customer account, analytics, advertising pixel or non-essential cookie is approved. | Separates the approved customer-facing form from the still-unapproved processing of personal data. | Owner/legal review of form schema, privacy notice, retention and data handling before implementation/release. |
| OI-06 Staff operations | No staff portal, admin workflow, enquiry assignment, staff account or internal SLA in release 1. Handle direct calls/emails using existing business processes outside the website. | No staff roles, permissions or response processes have been supplied. | Owner confirms whether this exclusion is acceptable and who handles direct contact. |
| OI-07 Sitemap/content | SUPERSEDED: DEC-BBE-011 now approves only Contact (including enquiry-form presence), supplied Address text, and evidence-backed Previous Work / Work Record. | Reflects the owner's latest explicit three-area first-release scope; prevents the older broad page proposal from being mistaken as approved. | Exact copy, genuine work evidence and permissions, legal notices and design/content approval remain open. |
| OI-08 Design/accessibility | Mobile-first responsive design; Hindi and English language scope approved under DEC-BBE-016; WCAG 2.2 AA remains a proposed engineering target, not a compliance claim. | Establishes quality direction without claiming conformance prematurely. | Final copy/layout/switcher behavior, visual tokens, accessibility test scope and evidence. |
| OI-09 Technical/hosting | Static-first architecture; HTTPS required; no paid domain/hosting purchase, vendor commitment, external API or customer-data region decision until owner approval. | Keeps first release simple and avoids unapproved spending/data processing. | Domain/DNS ownership, provider, budget, data-region constraints and release authority. |
| OI-10 Operations/release | Do not publish to production until a named release owner, monitoring contact, backup/restore plan (where applicable), incident route and rollback procedure are recorded and tested. | Prevents an unmanaged public launch. | Name/role of responsible people and operational responsibilities. |
| OI-11 Acceptance | Require approved content and scope, working phone/email links, accurate location selector, no unverified service claims, mobile/browser checks, accessibility checks, security/privacy review, documented exclusions and explicit owner sign-off. | Makes acceptance evidence measurable and prevents a visual-only sign-off. | Owner accepts measurable criteria and signs off the package/release. |

### Approval protocol for this proposal

The owner may approve the entire proposal, approve it with edits, or defer individual rows. A general instruction to “continue” is not approval of every business, legal, privacy, service or operational choice. Record the exact accepted row(s), approver, date and evidence. Convert only accepted decisions into stable WREQ-* records in Specification 31. Until then, every row above remains PROPOSED — OWNER APPROVAL REQUIRED and all existing publication/production gates remain in force.

**Current result (historical proposal):** This proposal remains a source of unapproved suggestions only. DEC-BBE-007, DEC-BBE-009, DEC-BBE-010 and DEC-BBE-011 supersede conflicting parts. The broad sitemap in the OI-07 row below is superseded by DEC-BBE-011; the proposed 90-day deletion default in Section 19.4 is superseded by the owner's long-term retention preference in DEC-BBE-010. All remaining unapproved form fields, privacy, legal, brand, design, hosting and release choices remain proposals and must not be implemented as owner-approved decisions.


## 18. Owner-approved enquiry form and sole-owner handling — 2026-12-27 (DEC-BBE-007 / DEC-BBE-009)

The owner explicitly decided: “Enquiry form bhi hona chahiye.” The first official BI-BUGS website release shall include a website enquiry form in addition to the owner-provided public phone numbers and email address. This resolves the form-presence portion of OI-04 only.

**Not yet specified or approved:** exact fields and requiredness; customer data purpose/minimization; whether to collect phone, email, address, selected location, property type, pest/service, preferred date, photos or notes; consent and privacy wording; storage/submission destination; retention/deletion; authorized recipients and staff roles; assignment/status workflow; notifications; acknowledgement; spam/abuse controls; response-time promise; and failure handling. Do not collect/transmit personal data or claim the form is operational until OI-05/OI-06 and relevant security/hosting requirements are approved and implementation is verified.

**Still excluded unless separately approved:** appointment booking, online payment/deposit, customer login/account, WhatsApp integration and callback/response-time promise. A request for a callback is not implied by the form-presence decision.

**Status:** Enquiry form presence OWNER APPROVED; form schema, privacy/data lifecycle and staff handling OPEN; NOT IMPLEMENTED, NOT TESTED, NOT RELEASED.

## 19. Assistant-prepared first-release enquiry and website baseline — 2026-12-26 (HISTORICAL PROPOSAL; PARTLY SUPERSEDED)

**Supersession notice (2026-12-27):** This section is retained as dated proposal history, not as the current approved sitemap or data-retention policy. DEC-BBE-011 replaces Section 19.5's seven-page sitemap with Contact, Address and Previous Work / Work Record only. DEC-BBE-010 replaces Section 19.4's proposed 90-day post-closure deletion default with the owner's long-term retention preference and no automatic time-based deletion, subject to applicable law, customer rights, minimum-data and security controls. DEC-BBE-009 replaces any implication of unspecified staff recipients with sole-owner handling and `bibugspest24@gmail.com` as the sole designated destination. DEC-BBE-007 approves form presence only, not the fields or processing. No other proposal in this section is thereby approved.

The owner asked the project team to use sensible defaults, finish the documentation quickly, and present the completed draft for later review. This authorizes a coherent proposal; it does not silently convert unreviewed privacy, legal, operational, service, or hosting decisions into owner-approved facts.

### 19.1 Proposed enquiry form fields

| Order | Field | Required? | Proposed validation / handling |
|---:|---|---|---|
| 1 | Full name | Yes | Trim whitespace; sensible length limit; plain text only |
| 2 | Mobile number | Yes | India-first 10-digit validation with country-code support if international enquiries are later enabled; no assumed OTP |
| 3 | Email address | No | Validate format only when supplied |
| 4 | State / UT | No | Searchable selector from the location reference catalogue |
| 5 | City / district / locality | No | Searchable text/selector; never infer service availability |
| 6 | Property type | No | Home, apartment/society, shop/office, hotel/restaurant, warehouse/factory, institution, other |
| 7 | Pest / service of interest | No | Select from candidate catalogue, labelled as interest rather than confirmed availability |
| 8 | Enquiry message | Yes | Plain text, bounded length, escaped on display |

Deliberately exclude full street address, exact geolocation, government ID, date of birth, payment details, photographs/file uploads, health details, preferred appointment slot, marketing opt-in, account password and other sensitive data from the initial form.

### 19.2 Proposed consent and notice pattern

- Show a concise privacy notice adjacent to submit, linked to a full privacy page before launch.
- Draft acknowledgement: "I have read the Privacy Notice and agree that BI-BUGS may use the information I submit to review and respond to this enquiry."
- Do not pre-tick the acknowledgement.
- Do not bundle marketing consent with enquiry handling.
- Final notice, lawful basis as applicable, processor disclosures, retention and contact route require jurisdiction-specific review and owner approval.
- Do not collect or transmit live personal data until these approvals and the secure processing path are complete.

### 19.3 Proposed submission and staff workflow

1. Browser validates required fields and provides accessible inline errors.
2. Server validates all fields again, normalizes input, limits request size, rejects malformed payloads and applies rate/abuse controls.
3. Submit only over HTTPS to a controlled backend endpoint. Never place secrets or customer data in frontend source, URL query strings, analytics events or Git.
4. Store only approved minimum fields in an access-controlled enquiry store; encrypt at rest where supported and restrict access to authorized staff.
5. Show a neutral success message only after durable server acceptance. Do not promise a callback time.
6. Staff review the queue and contact the customer using the supplied channel.
7. Proposed statuses: NEW -> REVIEWING -> CONTACT_ATTEMPTED -> RESOLVED; CLOSED_WITHOUT_ACTION requires a reason. Keep an audit trail for status/assignment changes.
8. Provide a failure message if submission is not accepted; never silently discard or claim success.
9. Provide a documented deletion/retention process and handle access/deletion requests through the approved privacy contact.

The project owner is the sole owner/founder and sole authorized enquiry handler (DEC-BBE-009). The sole designated enquiry destination is the official company email bibugspest24@gmail.com. No other staff access or recipient is authorized. No third-party mail provider, personal email, response-time promise or escalation commitment is assumed. Secure delivery, privacy, retention/deletion and failure handling remain gated by OI-05 and release verification. DEC-BBE-010 sets the owner preference for long-term retention with no automatic time-based deletion, subject to applicable law, valid customer rights, minimum-data and security controls.

### 19.4 Historical proposed data lifecycle defaults — PARTLY SUPERSEDED BY DEC-BBE-010

- The former 90-day post-closure deletion proposal is withdrawn and is not the current retention direction.
- Owner decision DEC-BBE-010: retain customer enquiries long-term; do not apply automatic time-based deletion. This is a retention preference, not permission to collect data before privacy/security controls are approved.
- Applicable law, valid customer rights, minimum-data principles, secure access, correction/export/restriction/deletion requests, legal holds and documented review remain mandatory.
- Exact lawful basis, privacy notice, data fields, access controls, storage/delivery, backup lifecycle, incident response and secure deletion exceptions remain open for review before any live personal-data processing.
- Any historical proposal for scheduled expiry or 90-day deletion must not be implemented as current policy.

### 19.5 Historical proposed first-release sitemap — SUPERSEDED BY DEC-BBE-011

The following seven-page list is retained only to preserve proposal history. It is not the approved release-1 sitemap. Use Specification 31 Section 28 / DEC-BBE-011 as the controlling requirement.

1. Home — concise company introduction, primary enquiry call to action, phone/email contact.
2. About — approved company facts only; no invented history, licence, certification, guarantee or testimonial.
3. Services — grouped candidate catalogue; only individually approved services may be presented as offered.
4. Service Areas — location selector and clear distinction between selectable places and verified service coverage.
5. Enquiry / Contact — enquiry form, approved phone/email and owner-provided office address if public display is confirmed.
6. Privacy Notice — approved data-use, retention, rights/contact and processor information.
7. Terms / Safety Disclaimer — publish only after content review; no unsupported treatment or safety claims.

No customer login, online payment, direct booking, staff portal, WhatsApp integration, live chat, public price list, reviews/testimonials, or appointment calendar in the proposed first release.

### 19.6 Proposed visual and content defaults

- Mobile-first, fast-loading, accessible semantic HTML; clear navigation and one primary enquiry action.
- Clean professional visual direction using restrained dark navy, white/light neutral surfaces and a green accent; draft tokens only, not an approved corporate brand.
- Use readable system fonts until approved brand fonts are supplied.
- No fabricated logo, unlicensed imagery, fake staff/customer photos, fake reviews, unsupported certification badges or invented statistics.
- Prepare Hindi/English-ready structure; owner must confirm launch languages and approve translations.
- WCAG 2.2 AA is the proposed accessibility target; test contrast, keyboard flow, focus, labels, errors, screen-reader announcements and touch targets before release. Do not claim conformance until tested.

### 19.7 First-release exclusions and release gates

The first release is an information and enquiry website, not a full business operating system. Booking, payment, customer accounts, technician dispatch, CRM automation, inventory, invoices, AI chat, analytics tracking and third-party messaging are deferred unless separately approved.

Before production: approve service content and per-service coverage; approve public identity/brand and sitemap; approve privacy/data lifecycle and staff ownership; choose domain/hosting and budget; complete threat model and security tests; verify enquiry delivery, abuse protection, backup/deletion, accessibility, mobile performance, monitoring, incident and rollback procedures; obtain explicit release approval.

### 19.8 Status

**Status:** PROPOSED BASELINE — READY FOR OWNER REVIEW, NOT OWNER-APPROVED IN FULL.
**Owner authority used:** instruction to prepare sensible defaults and present the result for later review, plus DEC-BBE-007 approval of enquiry-form presence.
**Still open:** exact field approval; privacy/legal review and lawful data lifecycle; secure delivery/handling details; operational response policy; service availability and coverage; public brand/content and genuine portfolio evidence/permissions; launch languages/accessibility; domain/hosting/budget; final acceptance. DEC-BBE-009 fixes the sole owner/recipient authority; DEC-BBE-010 fixes the long-term retention preference; DEC-BBE-011 fixes the three-area sitemap. These decisions do not authorize implementation or personal-data processing.


### 20. Requirement traceability validator — 2026-12-26

The read-only control `scripts/validate_website_requirement_traceability.py` checks the WREQ definition inventory, approved-versus-proposed boundary, OI-01–OI-11 register completeness/status, and requirement-to-decision references. Its tests are in `testing/test_validate_website_requirement_traceability.py`. A PASS is a repository-integrity result only; it does not approve the open workbook decisions or authorize personal-data processing.


## 21. Owner-accepted Release 1 defaults — 2026-12-27 (DEC-BBE-012)

The project owner instructed: “Pahle ise dalo bad me jab lagega ham update kar dege abhi ye pura karo.” This accepts the eleven conservative defaults presented for OI-01–OI-11 as the current Release-1 baseline. The canonical record is DEC-BBE-012. Future changes must be recorded as dated amendments/new decisions; historical decisions are not overwritten.

| OI | Accepted current disposition | Deferred detail / hard boundary |
|---|---|---|
| OI-01 Identity/brand | Display `BI-BUGS Pest Control Services Pvt Ltd` as plain text only. | Logo, colours, fonts, imagery, final visual identity and exact public copy remain deferred; no invented credentials or claims. |
| OI-02 Services/claims | No public Services page or unverified service claims in Release 1; 113 candidates remain internal/future reference. | Per-service capability, delivery model, coverage, compliance and publishable claims require later evidence and owner approval; DEC-BBE-008 exclusion remains absolute. |
| OI-03 Contact/geography | Display only supplied phone/email and the supplied Morena address text. | No map pin, coordinates, hours, emergency promise, selector or blanket service coverage in Release 1. |
| OI-04 Enquiry journey | Form presence remains required alongside phone/email. | No live personal-data collection/transmission until fields, purpose, privacy and secure workflow are approved and tested; no booking/payment/callback promise. |
| OI-05 Privacy/data | No analytics/advertising trackers or unnecessary cookies; no live customer-data processing before review. DEC-BBE-010 retention preference remains bounded by law/customer rights/security. | Fields, lawful basis, notice/consent, processors, access, rights, backup and secure deletion remain mandatory later gates. |
| OI-06 Operations | Sole owner handles enquiries; sole designated destination remains `bibugspest24@gmail.com`. | No other staff, recipient or live delivery claim; secure delivery, abuse/failure handling and end-to-end tests remain required. |
| OI-07 Content/portfolio | Release 1 remains Contact, Address and Previous Work; empty/withheld portfolio is acceptable. | Only genuine completed jobs with evidence and publication permission may be shown; exact copy/legal notices remain deferred. |
| OI-08 Design/accessibility | Responsive mobile-first, semantic HTML, keyboard operability, visible focus, labelled controls and readable contrast. Hindi/English language scope is approved under DEC-BBE-016; WCAG 2.2 AA remains a target. | Brand assets, final copy/layout/switcher behavior and measured conformance remain pending; do not claim compliance before testing. |
| OI-09 Technical/hosting | Static-first/minimal-dependency architecture where suitable; HTTPS required. | No domain/hosting purchase, DNS change, external processor, budget commitment or production customer-data storage without separate approval. |
| OI-10 Operations/release | Owner remains business decision authority; documented monitoring, incident route, backup/recovery and rollback required before launch. | Operational implementation, named support contact, tests and release evidence remain later gates. |
| OI-11 Acceptance | Apply the Release-1 acceptance criteria in Specification 36 Section 8; documentation acceptance and production release are separate. | Explicit package acceptance and separate production-release approval remain pending; no automatic launch authorization. |

**Status interpretation:** The owner has now dispositioned all eleven groups by accepting the conservative default or explicitly deferring unresolved detail. This closes the decision/disposition-capture task; it does not mean every detailed business, legal, privacy, hosting or operational question is fully specified. The requirement traceability register may continue to show six groups with unresolved details, because those are intentionally deferred gates rather than unrecorded owner questions.

**No-coding / no-release rule:** No new product coding before Documentation Phase 1 acceptance. No real customer personal-data collection/transmission, public service-availability claim, portfolio publication, purchase, DNS change, hosting commitment or production release without the separate evidence and approval gates above.


## 22. Owner-approved enquiry field inventory and responsive design direction — 2026-12-27 (DEC-BBE-014)

The owner accepted the proposed six-field inventory and high-level design direction by replying “Sab sahi h” after the assistant presented both.

| Form field | Owner-approved concept | Requiredness | Data/processing status |
|---|---|---|---|
| 1 | Name | REQUIRED — owner-approved by DEC-BBE-015 | Personal-data processing not approved |
| 2 | Mobile number | REQUIRED — owner-approved by DEC-BBE-015 | Personal-data processing not approved |
| 3 | Email address | OPTIONAL — owner-approved | Personal-data processing not approved |
| 4 | City/District | OPTIONAL — owner-approved by DEC-BBE-015 | Location/personal-data processing not approved |
| 5 | Pest-control problem | REQUIRED — owner-approved by DEC-BBE-015 | Processing not approved |
| 6 | Message | OPTIONAL — owner-approved by DEC-BBE-015 | Free text may contain unnecessary personal data; processing not approved |

**Approved presentation direction:** Modern, professional, mobile-first and responsive. Preserve labelled controls, keyboard operation, visible focus, readable contrast and WCAG 2.2 AA as a target to be measured, not a compliance claim.

**Still blocked / unresolved:** Detailed validation and length limits; purpose/lawful basis; privacy notice and consent; data minimization; storage/submission provider; secure email delivery; encryption, access control and audit; anti-spam/rate limiting; acknowledgement and error handling; backup/recovery; rights handling; retention implementation; legal review; end-to-end tests. The only designated destination remains `bibugspest24@gmail.com`, with the project owner as sole authorized handler under DEC-BBE-009. No live email integration is approved.

**Explicit exclusions:** No attachments/photos, postal address, property type, preferred date/booking, payment, customer account, WhatsApp, analytics, advertising trackers or additional fields. A new owner decision is required before adding them.

**Phase-2 status:** Field inventory and high-level design direction are approved and converted into WREQ-CJ-004 and WREQ-UX-001. Processing/data-protection workflow and detailed design remain open; no product implementation is claimed.



## 23. Atomic Release-1 content requirements — M-107 (2026-12-27)

The accepted conservative defaults in DEC-BBE-012 have been converted into separately testable requirement records without expanding the owner's approved scope:

| Requirement | Owner-approved boundary | Release-1 acceptance evidence | Explicit non-approval |
|---|---|---|---|
| WREQ-ID-001 | Exact plain-text identity only | Rendered text equals `BI-BUGS Pest Control Services Pvt Ltd`; no unapproved brand/credential assets | Logo, palette, tagline, claims |
| WREQ-CNT-001 | Two supplied phone numbers and sole company email | Exact text/links; no extra recipient or promise | WhatsApp, hours, emergency SLA, alternate recipient |
| WREQ-ADDR-001 | Supplied Morena head-office text only | Exact address rendering; no inferred coordinates or coverage | Map pin, hours, branch/service-area claim |
| WREQ-WORK-001 | Evidence and permission gate; empty/withheld by default | Every shown item traces to owner evidence and publication permission | Fabricated examples, customer details/media without permission |

These requirements derive from DEC-BBE-009, -011 and -012. They do not create new owner decisions or authorize implementation, personal-data processing, hosting, purchases or production release. The source decisions remain controlling if wording is revised later.



## 24. Enquiry privacy/data-flow discovery proposal — M-108 (2026-12-27)

**Status:** PROPOSAL ONLY — NOT OWNER APPROVED; not a privacy policy or legal opinion.

### Proposed purpose and boundaries

- Candidate purpose: respond to and manage the visitor's pest-control enquiry only. Owner and qualified legal/privacy review are required before adopting this wording.
- Six owner-approved field concepts remain the maximum candidate set under DEC-BBE-014. DEC-BBE-015 approves Name, Mobile number and Pest-control problem as required; Email, City/District and Message are optional. Detailed validation and all processing gates remain open.
- No marketing, unrelated reuse, advertising, analytics, profiling, sale, geolocation, government identifiers, exact street address, attachments, payment details, account credentials or deliberate collection of health/sensitive data.
- No data collection/transmission is permitted until the complete OI-05/OI-06 gate is approved and implemented/tested.

### Candidate data-flow options (none selected)

| Option | Candidate flow | Benefits | Additional risks / approvals |
|---|---|---|---|
| A — first-party endpoint to approved company email, no application DB | Browser → HTTPS endpoint → server validation/abuse controls → approved mail provider → bibugspest24@gmail.com | Lowest application data footprint; no new owner portal | Mail provider still processes/retains data; provider/processor, terms, region, encryption, mailbox security, logs, retries and end-to-end receipt must be reviewed; no provider is selected |
| B — application database plus owner-only access | Browser → HTTPS endpoint → validation → encrypted database → owner-only authenticated interface; optional notification | Structured records and auditable workflow | Adds database, authentication, recovery, backup, deletion/rights, admin interface and larger attack surface; owner portal is not in approved R1 sitemap; separate decision required |
| C — external form processor | Browser → third-party form service → company email | May reduce custom backend work | Adds processor, data sharing, transfer, retention and contractual review; no third-party processor is approved |

**Working recommendation for review only:** evaluate Option A first because Release 1 is intentionally limited and the owner wants a single company-email destination. This is not an owner selection; no provider or integration is authorized. If Option A cannot meet security, rights, retention or reliability requirements, do not silently switch to B/C — return with a documented comparison for approval.

### Proposed data inventory and risk

| Field concept | Data category | Minimization / handling note |
|---|---|---|
| Name | Identifying data | No title, surname or identity document unless separately justified and approved |
| Mobile number | Contact data | Use only for the requested enquiry; no SMS/WhatsApp or marketing without separate approval |
| Email (optional) | Contact data | Optional as explicitly approved; do not require it |
| City/District | Coarse location | Do not infer GPS, precise address or service coverage |
| Pest-control problem | Free-text service context | May reveal unnecessary personal/sensitive details; provide a caution only after copy approval; do not request health details |
| Message | Free text | May contain incidental personal data; limit length after owner approval; redact from logs and test fixtures |

### Proposed controls and unresolved evidence

1. Define and approve purpose, lawful basis and privacy notice/consent approach after qualified review of applicable law and jurisdiction.
2. Identify the provider/processor, data region, transfer terms, retention behavior, security controls and subcontractors; currently UNKNOWN.
3. Confirm the official mailbox provider, owner-only access, MFA, recovery, forwarding rules and backup/retention behavior; currently UNKNOWN.
4. Use HTTPS, server-side allowlist validation, request-size limits, rate limiting, abuse controls and safe error messages.
5. Keep personal data out of URLs, browser storage, analytics, logs, source control and public error output; no full message-body logging.
6. Decide delivery success semantics; test provider acceptance versus actual owner mailbox receipt, duplicates, retries, outage and failed-send behavior.
7. Record rights request, correction/export/restriction/deletion and incident-handling routes before processing begins.
8. Preserve DEC-BBE-010 long-term retention preference only within applicable law, customer rights, minimization, security, review/archive and backup controls. Do not invent a fixed deletion period.
9. Use synthetic test data only; do not use real customer data in development/testing.

**Gate status:** OI-05 and OI-06 remain PARTIALLY RESOLVED with live processing BLOCKED. WREQ-DATA-001 in Specification 31 records this proposal as PROPOSED. No personal-data processing or email integration is authorized.



## 25. Owner-approved enquiry requiredness and validation boundary — M-109 / DEC-BBE-015 (2026-12-27)

**Status:** FIELD REQUIREDNESS OWNER-APPROVED; detailed validation and processing remain open.

| Field | Owner-approved requiredness | Suggested input behavior (not approved) | Still needs owner/engineering decision |
|---|---|---|---|
| Name | REQUIRED — owner-approved | Plain text; allow Unicode; no identity document | Maximum length and detailed validation |
| Mobile number | REQUIRED — owner-approved | Text input; allow common formatting and optional country prefix; no OTP | Accepted number formats and server-side validation |
| Email address | OPTIONAL — owner-approved | Syntax validation only; no verification email | Maximum length and server-side validation |
| City/District | OPTIONAL — owner-approved | Plain text proposal; no exact address or selector in Release 1 | Confirm free text vs future controlled list; maximum length |
| Pest-control problem | REQUIRED — owner-approved | Visitor-written text proposal; no invented service dropdown | Confirm free text vs controlled options; maximum length |
| Message | OPTIONAL — owner-approved | Additional notes; no attachments | Maximum length and validation |

**Suggested technical rules:** trim surrounding whitespace; validate on server; allow legitimate Unicode names/place names; avoid narrow ASCII-only patterns; reject unsafe control characters/markup; encode output; provide accessible field errors; never log full message bodies. Final maximum lengths and phone-format policy remain unselected. No OTP, SMS, WhatsApp, third-party CAPTCHA, analytics, tracking or attachments are included in this proposal.

**Privacy gate:** This proposal does not authorize processing. WREQ-DATA-001 remains PROPOSED; no field may collect/transmit live customer data until purpose/lawful basis, notice/consent, provider/processor, retention/rights and security tests are approved.

**Owner action completed — DEC-BBE-015:** Name, Mobile number and Pest-control problem are REQUIRED; City/District and Message are OPTIONAL. Email remains OPTIONAL under DEC-BBE-014. Detailed limits, phone formats, error behavior, privacy and processing remain open.



## 26. Release-1 low-fidelity information architecture proposal — M-110 (2026-12-27)

**Status:** PROPOSAL FOR OWNER REVIEW — NOT APPROVED.

### Proposed hierarchy

1. Header: exact plain-text business identity; three navigation destinations only.
2. Contact: supplied phone/email values, followed by the six-field enquiry form only after privacy/security processing gates pass.
3. Address: exact supplied Morena head-office address; no map, coordinates or service-coverage claim.
4. Previous Work / Work Record: genuine approved records only; otherwise empty or withheld.
5. Minimal footer: no extra marketing claims or unsupported operating-hours promise.

### Layout recommendation (not selected)

- Wide viewport: compact header/navigation; Contact content can use two columns for contact channels and form.
- Small viewport: single-column stacked layout, readable spacing and no horizontal overflow.
- Address is text-first; Work Record does not use fabricated sample cards.
- Navigation may use either three separate page routes or one page with three anchor-linked sections. The owner-approved sitemap names three areas but does not yet select the route model. This proposal recommends evaluating the simpler three-anchor single-page model first; owner approval is still required.

### Design and content boundaries

- Modern, professional, mobile-first is the approved high-level direction. Any neutral palette, typography, spacing scale or component style used in a prototype remains temporary until owner approval.
- No logo, hero slogan, service list, map, service-area selector, reviews, testimonials, awards, guarantees, booking, payment, account, staff portal, chat, WhatsApp, external widgets, analytics or advertising trackers.
- Launch languages are not selected. Hindi-only, English-only and bilingual are all unresolved; translated content requires review.
- Accessibility target remains WCAG 2.2 AA, not a compliance claim; test actual rendered pages.

**Owner decision still needed:** separate pages vs one page with three sections; language(s); final navigation labels/copy; any approved brand assets/palette. WREQ-UX-002 records the proposed layout without approving these choices.


## 27. Enquiry security threat model and release-blocking evidence — M-112 (2026-12-27)

**Status:** PROPOSED SECURITY BASELINE — NOT IMPLEMENTED OR APPROVED FOR LIVE PROCESSING.

Specification 15 Section 90.2 records the assets, trust boundaries, threat actors, STRIDE-oriented threat register, mitigations and release-blocking evidence for a future enquiry flow. The corresponding future security test plan is in Testing Specification 18 Section 89.5. It is constrained by DEC-BBE-009 (sole owner handler and sole company-email destination), DEC-BBE-015 (owner-approved field requiredness), WREQ-DATA-001 (privacy/data-flow proposal only) and the current three-area Release-1 scope.

**Threat classes covered:** spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privilege.

**No implied approval:** No endpoint, provider, processor, database, mailbox integration, security control deployment, privacy notice, lawful basis, consent wording, live data collection or production release is approved by this threat model.

**Owner/security evidence still required:** approved purpose and data flow; qualified privacy/legal review; provider/processor and data-region approval; mailbox MFA/recovery/access review; server-side schema and abuse controls; injection/XSS/CSRF/authorization/secret tests as applicable; leakage scans; synthetic end-to-end delivery/failure tests; rights/retention/backup/incident procedures; accessibility and explicit production-release approval.


## 28. Owner-only enquiry handling lifecycle proposal — M-113 (2026-12-27)

**Status:** PROPOSAL FOR OWNER REVIEW — NOT AN APPROVED OPERATIONAL PROCEDURE OR SOFTWARE WORKFLOW.

The candidate manual workflow, conceptual lifecycle, handling boundaries and preconditions are documented in Specification 36 Section 15. DEC-BBE-009 remains controlling: the project owner is the sole authorized enquiry handler and bibugspest24@gmail.com is the sole designated destination.

**No implied approval:** No staff recipient, shared inbox, CRM, portal, database, status UI, automatic acknowledgement, response-time promise, escalation rule, automated reminder or live processing is approved. The proposed lifecycle labels are conceptual only. WREQ-DATA-001 and the security/privacy gates remain mandatory before any real data is collected or transmitted.


## 29. Release-1 public copy drafts — M-114 (2026-12-27)

**Status:** HISTORICAL DRAFT OPTIONS — bilingual language scope was later approved under DEC-BBE-016; exact copy remains under editorial review and is not published.

Specification 36 Section 16 contains restrained English and Hindi alternatives for the three approved areas only. DEC-BBE-016 later selected both Hindi and English; M-126 provides a reconciled recommended copy/IA proposal. These drafts still require final editorial approval. They use only owner-supplied identity, contact and address facts; the Previous Work area remains empty/withheld until genuine evidence and publication permission exist.

**No implied approval:** No service claim, availability/coverage, operating hours, emergency promise, response-time, certification, guarantee, pricing, testimonial, portfolio example, map pin or live enquiry processing is added. Exact language, CTA and final copy remain owner decisions.


### 29.1 English public-copy option

**Business identity**
BI-BUGS Pest Control Services Pvt Ltd

**Contact**
Heading: Contact

Body: For an enquiry, contact BI-BUGS Pest Control Services using the phone numbers or email below.

Phone: 7049967806
Phone: 7869120139
Email: bibugspest24@gmail.com

**Address**
Heading: Head Office

Body: Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001.

**Previous Work / Work Record**
Proposed empty-state copy: Verified work records will be shown here only after they have been reviewed and approved for publication.

### 29.2 Hindi public-copy option

**व्यावसायिक पहचान**
BI-BUGS Pest Control Services Pvt Ltd

**संपर्क**
शीर्षक: संपर्क करें

विवरण: पूछताछ के लिए नीचे दिए गए फोन नंबर या ईमेल के माध्यम से BI-BUGS Pest Control Services से संपर्क करें।

फोन: 7049967806
फोन: 7869120139
ईमेल: bibugspest24@gmail.com

**पता**
शीर्षक: मुख्य कार्यालय

विवरण: Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001.

**पूर्व कार्य / कार्य रिकॉर्ड**
प्रस्तावित खाली-अवस्था संदेश: सत्यापित कार्य रिकॉर्ड की समीक्षा और प्रकाशन की अनुमति मिलने के बाद ही उन्हें यहाँ दिखाया जाएगा।

### 29.3 Publication and content safety rules

- Do not add claims such as “India's No. 1”, “trusted”, “certified”, “guaranteed”, “24/7”, “emergency response”, years of experience, customer counts, success rates, prices, discounts or testimonials without evidence and separate owner approval.
- Do not imply the enquiry form is live. Its presence is approved, but real-data processing remains blocked by WREQ-DATA-001 and the M-112 security gates.
- Do not create sample portfolio entries. Keep Previous Work empty or withheld until genuine completed-work evidence and publication permission exist.
- Do not add service catalogue, service-area claims, map pin, opening hours, response-time promise, booking/payment, WhatsApp, customer account or staff contact.
- Preserve the exact supplied phone numbers, email and address. Do not translate or normalize the address or legal/display identity.
- Bilingual language scope is closed by DEC-BBE-016. Final terminology, CTA, punctuation, capitalization, switcher/default behavior and exact public copy remain review items under M-126.
## 30. Release-1 measurable acceptance checklist and verification matrix — M-115 (2026-12-28)

**Status:** PARTIALLY OWNER-ACCEPTED REQUIREMENT DIRECTION — DEC-BBE-017 accepts the amended Release-1 acceptance direction and the specific validation items it records. The full technical acceptance matrix, unapproved thresholds and all runtime evidence remain open. This does not authorize implementation, live enquiry processing, publication or production release.

### 30.1 Scope and evidence rules

The Release-1 acceptance scope is limited by DEC-BBE-011 to: (1) Contact, including the presence of the six-field enquiry form; (2) the exact supplied Morena address; and (3) Previous Work / Work Record, which may remain empty/withheld. DEC-BBE-015 controls field requiredness. All checks below must be evidenced against the actual build before release; a document or source-code assertion alone is insufficient where rendered or runtime behavior is specified.

| ID | Acceptance criterion | Pass evidence | Block / fail condition |
|---|---|---|---|
| ACC-CNT-01 | Contact displays exactly the two supplied phone numbers and `bibugspest24@gmail.com`; phone/email links, if present, resolve to those exact values | Rendered-page capture plus automated text/href assertions | Missing, altered or extra contact destination; invented hours or response promise |
| ACC-FRM-01 | Form presence only until privacy/security gates pass; six concepts exactly: Name, Mobile number, Email, City/District, Pest-control problem, Message | Rendered form inventory and field-name assertion | Extra field, omitted field, or form implies live submission while gated |
| ACC-FRM-02 | Requiredness exactly follows DEC-BBE-015: Name, Mobile number, Pest-control problem required; Email, City/District, Message optional | DOM/accessibility-tree inspection and synthetic client/server validation after implementation approval | Any requiredness mismatch or client-only validation where server processing is later approved |
| ACC-FRM-03 | No real customer data is collected, transmitted, stored or logged before WREQ-DATA-001 and security/legal gates are approved | Network inspection, endpoint/configuration inventory, synthetic-only test evidence | Any live endpoint, provider, database or third-party processor without approval |
| ACC-ADDR-01 | Address text exactly matches the owner-supplied address; no inferred coordinates, map pin, hours, branch or service coverage | Rendered text comparison | Any altered address or unsupported geographic/business claim |
| ACC-WORK-01 | Every public work item has genuine completed-job evidence and explicit publication permission; absent evidence means empty/withheld state | Per-item evidence and permission record, owner review record, rendered content check | Fabricated/example item, unsupported outcome, or identifiable media without permission |
| ACC-COPY-01 | Only explicitly owner-approved language and final copy are published | DEC-BBE-016 approves Hindi and English scope; exact copy still needs editorial approval and rendered text diff | Draft wording or switcher/default behavior treated as approved without review |
| ACC-SCOPE-01 | Public release contains only the three DEC-BBE-011 areas and approved content | Route/DOM/content inventory | Unapproved Services, Service Areas, FAQ, staff portal, booking, payment, account, WhatsApp, analytics or other page/function |
| ACC-MOB-01 | At agreed mobile, tablet and desktop viewports there is no unintended horizontal overflow; all content and controls remain usable | Recorded viewport matrix, screenshots and automated overflow checks | Clipped content, overlapping controls, unreadable layout or blocked keyboard access |
| ACC-A11Y-01 | Semantic headings/landmarks, programmatic labels, keyboard operation, visible focus, meaningful link names and accessible error association are verified; WCAG 2.2 AA remains a target, not a compliance claim | Automated scan plus manual keyboard/screen-reader/contrast review and documented findings | Critical/serious barriers unresolved or conformance claimed without evidence |
| ACC-SEC-01 | Applicable threat-model controls and negative tests pass using synthetic data; secrets and personal data are absent from public bundles/logs | Security review, secret scan, synthetic test report, redacted log/network review | Unresolved critical/high issue, unauthorized access, leakage or false success |
| ACC-COMP-01 | Agreed supported browser/device matrix passes all applicable checks | Versioned browser/device run log and defect disposition | Unsupported or untested target represented as verified |
| ACC-OPS-01 | Before production: hosting/domain authority, HTTPS, backup/recovery, monitoring, incident ownership and rollback are documented and tested | Approved runbook, recovery/rollback evidence, owner release record | Purchase/DNS change without approval, missing recovery evidence, or no explicit release approval |

### 30.1A M-124 owner-decision disposition of acceptance criteria

| Acceptance ID | Owner-decision disposition | Evidence still required |
|---|---|---|
| ACC-CNT-01 | Supplied contact values are owner-approved under DEC-BBE-012 | Rendered text/link verification in the actual build |
| ACC-FRM-01 | Form presence and six field concepts are owner-approved under DEC-BBE-007/-014 | Rendered form inventory; live processing remains blocked |
| ACC-FRM-02 | Requiredness is owner-approved under DEC-BBE-015 | Rendered/accessibility-tree and later synthetic runtime evidence |
| ACC-FRM-03 | No live processing before privacy/security gates is the controlling boundary | Network/configuration evidence before any activation |
| ACC-ADDR-01 | Supplied Morena address and postal PIN are owner-approved under DEC-BBE-012/-017 | Rendered exact-text verification; no inferred map pin |
| ACC-WORK-01 | Genuine evidence/permission requirement and empty/withheld fallback are owner-approved under DEC-BBE-012 | Per-item evidence/permission if an item is ever published |
| ACC-COPY-01 | Hindi/English language scope is owner-approved under DEC-BBE-016 | Final wording, translations and editorial approval remain open |
| ACC-SCOPE-01 | Three public areas are owner-approved under DEC-BBE-011 | Actual route/content inventory after implementation |
| ACC-MOB-01 | Mobile-first responsive direction is owner-approved under DEC-BBE-014/-017 | Viewport/device thresholds and rendered tests remain open |
| ACC-A11Y-01 | Accessibility is a design requirement; WCAG 2.2 AA is a target, not an achieved or certified state | Defined test matrix, manual/automated evidence and unresolved-barrier review |
| ACC-SEC-01 | Feature-specific security design direction is owner-approved under DEC-BBE-017 | Implemented controls, synthetic negative tests and security evidence remain open |
| ACC-COMP-01 | No complete browser/device support matrix is owner-approved | Proposed matrix and compatibility test evidence |
| ACC-OPS-01 | Owner-controlled release and operational safeguards are required by DEC-BBE-012 | Hosting/operations decisions, tested recovery/rollback and explicit release authorization |

This table separates owner-approved requirement direction from test execution. It does not make every proposed threshold in the original M-115 matrix owner-approved. No website, form, security control or production operation is claimed implemented by this disposition.

### 30.2 Mandatory gate sequence

1. Hindi and English scope is owner-approved under DEC-BBE-016, and the amended acceptance direction is owner-approved only to the extent recorded in DEC-BBE-017. Final copy, layout/navigation and residual technical criteria still require review.
2. Owner and qualified privacy/legal review approve purpose, lawful basis, notice/consent, rights route and retention safeguards.
3. Owner approves data-flow/provider/processor/data-region and mailbox-security design; DEC-BBE-009 sole-owner handling and sole destination remain intact.
4. Engineering implements only the validation rules expressly approved in DEC-BBE-017; remaining field/request limits, abuse/failure behavior and architecture require documented review before implementation. Security review confirms applicable controls.
5. Product implementation is completed; synthetic-data tests, rendered accessibility/responsive checks, browser matrix and security tests pass.
6. Genuine Previous Work evidence and publication permissions are reviewed, or the area remains empty/withheld.
7. Hosting/operations, backup, monitoring, incident and rollback evidence are complete; owner explicitly authorizes production release.

A gate may be marked NOT APPLICABLE only with a recorded architecture-based rationale and reviewer evidence. “Not tested”, “not applicable” and “blocked” are distinct states. No test may use real visitor data before the processing gate passes.

### 30.3 Explicitly unresolved thresholds and decisions

Do not invent numeric performance budgets, supported browser versions, device list, uptime/response SLA, recovery-point/recovery-time targets, remaining unapproved field limits, rate limits, retention period, legal basis or provider-specific delivery guarantees. DEC-BBE-017 already approves Name 2–80 characters, an Indian 10-digit mobile with common +91/space/hyphen formatting and no OTP, optional email syntax validation, optional Message maximum 2,000 characters, selectable required problem choices and bilingual accessible errors. Exact normalization, remaining field limits and error wording still require design/review. Provider acceptance must never be conflated with actual mailbox receipt.

### 30.4 Release decision record

The release decision must identify the exact commit/artifact, test report, unresolved defects and accepted risks, privacy/security approvals, portfolio evidence status, operational readiness, rollback reference and explicit owner authorization. A passing repository test suite or GitHub push is not a release decision.
## 31. Enquiry validation and privacy-ready UX proposal — M-116 (2026-12-28), reconciled by M-119/DEC-BBE-017

**Current status:** PARTIALLY SUPERSEDED. DEC-BBE-017 explicitly approves several validation rules below; the remaining numeric suggestions from M-116 are still proposals only. This section is not a live-processing authorization.

### 31.1 Current field contract and approval state

| Field | Requiredness | Current controlling rule | Remaining detail |
|---|---|---|---|
| Name | Required | **OWNER APPROVED:** 2–80 characters; Unicode-safe text handling | Exact whitespace/control-character normalization and bilingual error wording |
| Mobile number | Required | **OWNER APPROVED:** Indian 10-digit mobile; common +91, spaces and hyphens accepted; no OTP | Exact normalization algorithm and negative/edge-case test matrix; do not broaden formats silently |
| Email | Optional | **OWNER APPROVED:** syntax validation when supplied | Earlier 254-character maximum remains a proposal, not an owner-approved limit |
| City / locality | Optional | DEC-BBE-017 replaces the old free-text City/District direction with State → District → Tehsil → Ward selection; manual fallback remains | Exact hierarchy-field lengths and authoritative source coverage/licensing |
| Pest-control problem | Required | **OWNER APPROVED:** visitor selects a problem option; not a free-text-only requirement | Exact bilingual taxonomy editorial review; “Other” detail behavior and any length limit remain open |
| Message | Optional | **OWNER APPROVED:** maximum 2,000 characters | Exact multiline normalization and final bilingual error wording |

The former M-116 suggestions Name 1–100, Mobile 10–16 characters before normalization, and Pest-control problem free text 3–500 are superseded by DEC-BBE-017 and must not be used as current rules. Email maximum 254 and City/District maximum 100 remain unapproved proposals; they are not silently promoted. Requiredness remains governed by DEC-BBE-015. No additional fields are introduced.

Engineering/security review must verify safe request-body limits and server-side enforcement after the processing architecture is approved. No attachments, photos, property type, preferred appointment, payment, account, marketing or extra personal-data fields are added.

### 31.2 Proposed interaction and validation behavior

1. Show required/optional state in visible text and programmatic labels; do not rely on colour or placeholder text alone.
2. Validate requiredness in the browser for usability and repeat all validation on the server after an approved processing design exists. Client-side validation is never a security boundary.
3. Trim surrounding whitespace for required text fields; preserve meaningful internal spacing and Unicode. Do not silently rewrite names or local place names.
4. Associate each error with its field, move focus or announce the first error accessibly, and retain other valid entered values after a validation failure. Never include submitted personal data in error text.
5. Distinguish validation failure, service unavailable, timeout/unknown delivery state and confirmed provider acceptance. Never show success for an unknown or failed send. Provider acceptance is not proof of mailbox receipt.
6. Prevent accidental double submission in the interface, but do not claim exactly-once delivery unless the chosen provider/architecture demonstrates it. Retry policy and duplicate handling require provider-specific review.
7. Do not add external CAPTCHA, OTP, SMS, WhatsApp, analytics, tracking or third-party scripts as a shortcut. Abuse controls and any IP processing require privacy/security review.
8. Use synthetic data for all pre-approval tests. Do not connect a live endpoint or real mailbox while privacy/security gates remain closed.

### 31.3 Proposed privacy notice content checklist (not final legal copy)

Before live processing, a qualified reviewer must determine the applicable legal requirements and approve: (a) the specific enquiry-response purpose; (b) the appropriate lawful basis and whether consent or another notice/choice is required; (c) the exact fields and necessity of each; (d) the identity/contact details of the responsible entity; (e) provider/processor identity, purpose, data location and any transfers; (f) retention, review/archive and backup behavior consistent with DEC-BBE-010 and applicable rights; (g) access/correction/export/restriction/deletion request route; (h) security and incident contact/process; and (i) the exact notice wording, language and placement.

A candidate purpose statement for review is: “We use the information you submit to review and respond to your pest-control enquiry.” This is not an adopted lawful basis or approved privacy notice. Do not add a mandatory consent checkbox or claim consent is the required legal basis until qualified review determines the correct approach. Do not bundle marketing permission with enquiry handling.

### 31.4 Proposed security and delivery evidence

- No real-data endpoint until WREQ-DATA-001 is approved and the M-112 threat-model controls are implemented and independently checked as appropriate.
- HTTPS; strict server-side allowlist; bounded request body; safe output encoding; secrets outside source control; no personal data in URLs, analytics, browser storage, debug logs or public errors.
- Owner-only destination and access under DEC-BBE-009; mailbox MFA/recovery/forwarding and provider access must be verified.
- Provider/processor contract, subprocessors, data region/transfer, retention, backups, deletion/rights support and failure semantics documented before selection.
- Synthetic end-to-end tests must prove accepted, rejected, timeout/unknown, provider failure, duplicate and mailbox-receipt states without exposing real visitor data.
- Rate limits/abuse thresholds must be selected after threat analysis and privacy review; do not invent a threshold or retain IP identifiers without a documented need and approved retention.

### 31.5 Explicit unresolved decisions and gate

DEC-BBE-017 has since approved Name 2–80 characters, the Indian 10-digit mobile rule with common +91/space/hyphen formatting and no OTP, optional email syntax validation, optional Message maximum 2,000 characters, selectable problem choices and bilingual accessible errors. Remaining review is limited to exact normalization/error wording, unapproved Email/City/problem-detail limits, taxonomy/Other behavior, request/abuse thresholds, privacy purpose/lawful basis/notice, provider/data region, mailbox controls, rights/retention, failure handling and end-to-end evidence. WREQ-DATA-001 remains proposed; no form implementation or live processing is authorized.
## 32. Phase 2 exit-gate reconciliation — 2026-12-28 (M-117)

**Purpose:** Establish a single evidence-based disposition for every Phase 2 owner-input group (OI-01–OI-11), distinguish requirements-discovery closure from later legal/technical/production gates, and prevent unresolved items from being hidden by an aggregate percentage.

| Group | Phase 2 discovery disposition | Remaining evidence / gate | Can close by documentation alone? |
|---|---|---|---|
| OI-01 Identity/brand | Conservative Release-1 plain-text identity accepted under DEC-BBE-012; Hindi/English scope is already approved under DEC-BBE-016; M-126 copy draft ready | owner review of final bilingual copy/layout/navigation is a Phase 3 publication gate; exact public wording/CTA and optional brand assets remain review items | Phase 2 language scope closed; Phase 3 editorial gate remains |
| OI-02 Services/claims | Release-1 Services page and unverified claims excluded under DEC-BBE-011/-012; fertilizer/khad-bhandar exclusion remains | Per-service capability and compliance evidence are future-scope gates | Yes for Release-1 exclusion; no for future service publication |
| OI-03 Contact/geography | Supplied phones, email and Morena address captured; location selector deferred from Release 1 | Final copy review only for Release 1; service coverage/hours/map remain out of scope | Yes for scope exclusion; no for any new public claim |
| OI-04 Customer journey | Three-area Release-1 scope, form presence, six fields, requiredness and amended validation direction are recorded under DEC-BBE-011/-014/-015/-017 | Remaining normalization/error copy, unapproved optional-field limits, problem taxonomy/Other behavior, privacy and secure processing gates | Partly; approved rules are closed, remaining details and processing need review/evidence |
| OI-05 Privacy/data | Data-flow options and threat model documented; DEC-BBE-010 retention preference recorded | Qualified privacy/legal review, purpose/lawful basis, notice, rights, retention controls, data-flow and security evidence | No; qualified review and owner approval required |
| OI-06 Enquiry operations | Sole owner handler and sole company-email destination recorded under DEC-BBE-009 | Delivery provider, mailbox security, failure/retry evidence and approved operational procedure | No; provider and end-to-end evidence required |
| OI-07 Content/portfolio | Previous Work is evidence-gated; empty/withheld state is acceptable | Genuine completed-work evidence and publication/customer/media permissions, if any entry is to be shown | Yes for an intentionally empty state; no for publishing entries |
| OI-08 Design/accessibility | Mobile-first responsive direction accepted and Hindi/English language scope approved; M-126 proposes a three-area layout | Owner review of final bilingual copy/layout/navigation and one-page layout/switcher behavior is a Phase 3 gate; measurable accessibility/browser acceptance remains to be tested | Phase 2 direction documented; Phase 3 editorial/design and Phase 13 test gates remain |
| OI-09 Technical/hosting | Static-first and HTTPS preference recorded; no spend or DNS change authorized | Owner decision on domain control, provider, budget, data region and permitted integrations | No, explicit owner decision required |
| OI-10 Operations/release | Owner remains business authority; backup/monitoring/incident/rollback gates documented | Named operational contact/roles, tested recovery/rollback and release procedure | No, operational evidence required |
| OI-11 Acceptance | M-115 acceptance direction and measurable criteria documented; DEC-BBE-017 approves the amended requirement direction and named validation items | Review residual technical thresholds not covered by DEC-BBE-017; product-level execution evidence and separate production approval remain later gates | Partly; approved direction is closed, residual thresholds/evidence remain open |

**Phase 2 exit rule:** Phase 2 may be marked complete only when every requirement needed to define the approved Release-1 scope is either (a) owner-approved with testable acceptance criteria, or (b) explicitly excluded/deferred with an approved boundary and a named downstream gate; all privacy/data and enquiry-processing requirements must be sufficiently defined to prevent unsafe implementation. Phase 2 closure does not mean the website is implemented, legally cleared, hosted or released.

**Historical M-117 outcome — superseded by M-130:** NOT READY FOR PHASE 2 CLOSURE. At M-117, the phase boundary incorrectly mixed discovery outputs with downstream provider/legal/runtime approvals. M-130 Section 44 and Specification 37 Section 7 provide the corrected current rule: those downstream matters remain mandatory before activation/release, but are not Phase 2 blockers once their requirements and evidence dependencies are specified. The current technical baseline is READY FOR OWNER ACCEPTANCE; the owner’s explicit acceptance is the remaining formal closure condition.

**No silent defaults:** This register does not choose a provider, lawful basis, language, domain, budget, service claim, public portfolio item, staff role or production configuration. DEC-BBE-009 through DEC-BBE-015 remain controlling. No live customer data may be collected or transmitted. No product coding is authorized by this reconciliation alone.\n

## 33. Bilingual Release-1 language decision — M-118 (2026-12-28)

**Status:** OWNER APPROVED — DEC-BBE-016.

The owner selected **Hindi and English both** for Release 1. This closes the language-scope selection previously listed under OI-01/OI-08. Contact, Address and Previous Work must have equivalent Hindi and English content, with all owner-supplied facts kept consistent. Both variants require editorial verification before publication.

**Boundary:** This does not approve exact final wording/translation, default language, switcher/navigation behavior, URL structure, layout, legal/privacy text or publication. Do not infer these. WREQ-DATA-001 remains a separate privacy/security gate; no live personal-data processing is authorized.

**Supersession note for Section 31:** Earlier free-text City/District and free-text-only Pest-control problem suggestions are historical M-116 proposals. DEC-BBE-017 supersedes them with WREQ-GEO-002 and WREQ-CJ-006. Earlier numeric suggestions are superseded only where M-119 records an explicit owner-approved value; unmentioned limits remain unresolved.

## 34. Owner decision update — amended enquiry, location, Admin Panel and security direction (M-119, 2026-12-28)

**Status:** OWNER APPROVED — DEC-BBE-017; detailed architecture, data/provider and privacy/security gates remain open.

| Area | Owner decision | Still open / boundary |
|---|---|---|
| Name | Required; 2–80 characters | Final bilingual error copy and server implementation |
| Mobile | Required; Indian 10-digit number, common `+91`/space/hyphen formatting; no OTP | Normalization details and tests |
| Email | Optional; syntax validation if supplied | No verification email or live delivery implied |
| City / locality | Replace free text with State → District → Tehsil → Ward selection | Authoritative tehsil/ward data coverage and licensing |
| Current location | Optional permission-based map-assisted address fill; manual fallback and correction | Provider, processor, data region, privacy review; no background location |
| Pest-control problem | Required selectable choices for easy completion | Exact bilingual taxonomy and “Other” behavior to be drafted; do not imply service availability |
| Message | Optional; max 2,000 characters | Server enforcement and tests |
| Errors | Clear accessible Hindi/English validation messages | Final wording and rendered accessibility test |
| Public address | Full supplied Morena address including postal PIN 476001 | Exact map coordinates are not supplied/approved; do not infer a marker |
| Customer history | Owner can find prior records by name, mobile or address inside Admin Panel | Real data source, lawful basis, schema, matching, rights and retention review |
| Admin Panel | Protected owner-only User ID/password login | Auth design, hashing, recovery, session security, secrets and tests |
| Security | Prepare complete feature-specific security design and evidence gates | No control is claimed implemented/certified; no live data processing |
| Visual design | Complete, professional, trustworthy and easy customer journey | Final visual assets/copy and rendered usability/accessibility review |

**M-115/M-116 disposition:** Owner YES responses approve the amended measurable acceptance direction and the explicit validation rules above. Conflicting earlier proposal values are superseded only for the fields/rules expressly decided here. The selectable problem option taxonomy, full locality data coverage, map provider, customer-record schema and security implementation remain open sub-gates. DEC-BBE-015 requiredness remains in force.

**Hard boundary:** DEC-BBE-017 changes earlier release scope only where explicitly stated. The public information areas remain Contact, Address and Previous Work; Admin Panel and customer-history lookup are internal owner-only capabilities. No staff account, public lookup, live geolocation, customer-record import/storage, real enquiry submission, email delivery or production operation is authorized until applicable architecture, privacy/legal and security gates are approved and tested. Credentials and personal customer records must never be committed to Git.

**Historical proposal note for Sections 24–31:** The earlier free-text City/District and free-text-only pest-problem suggestions, and the assumption that Release 1 has no Admin Panel, are superseded by DEC-BBE-017 only within its explicit scope. The older text is retained as decision history; WREQ-CJ-006, WREQ-GEO-002, WREQ-ADM-001 and WREQ-SEC-001 are the current controlling requirements.

## 35. M-120 — Bilingual problem-choice taxonomy and Release 1 customer journey (2026-12-28)

**Status:** DOCUMENTATION PROPOSAL COMPLETE; OWNER-APPROVED SELECTABLE-CHOICE DIRECTION RECORDED IN DEC-BBE-017; exact labels/taxonomy remain proposed until final editorial review. No new owner approval is inferred.

### A. Proposed problem choices

The proposed single-select primary-problem list is: Termites / दीमक; Cockroaches / कॉकरोच; Rats or mice / चूहे; Mosquitoes / मच्छर; Bed bugs / खटमल; Ants / चींटियाँ; Flies / मक्खियाँ; Bees or wasps / मधुमक्खी या ततैया; Wood-damaging insects / लकड़ी को नुकसान पहुँचाने वाले कीट; Pipeline, drain or sewer pest issue / पाइपलाइन, नाली या सीवर में कीटों की समस्या; Multiple pest problems / एक से अधिक प्रकार के कीटों की समस्या; Other / अन्य समस्या; Not sure — need help identifying / पता नहीं — पहचानने में सहायता चाहिए.

These are customer-reported problem categories, not a published service catalogue or a promise that BI-BUGS treats every category. The excluded fertilizer/khad-bhandar category is not included. The customer may select one primary issue; “Multiple pest problems” covers more than one. “Other” may reveal a short optional detail input after content/privacy review. The problem choice remains required. Hindi wording needs editorial review for natural local usage before publication.

### B. Proposed customer journey

1. Visitor opens the bilingual Contact area and can access the published phone/email details.
2. Visitor chooses a language; exact default/switcher behavior remains a UI decision.
3. Visitor enters required Name and Mobile; optional Email and Message remain optional.
4. Visitor chooses one required primary pest-problem category from the proposed list.
5. Visitor may enter locality through State → District → Tehsil → Ward selection. Data coverage and availability must be visible; manual fallback remains available.
6. Visitor may explicitly request current-location assistance. Browser/device permission is requested only after that action; any suggested address is reviewable/editable; denial/unavailability does not block manual entry.
7. Visitor reviews all entered details. The interface must not imply successful submission until an approved, tested delivery path exists.
8. After the privacy, provider, security and operational gates pass, the approved enquiry is delivered only to the owner-controlled destination. The owner reviews it in the approved owner-only workflow.
9. Returning customer records, if lawfully held and approved, can be searched only by the owner inside the protected Admin Panel. Public visitors cannot search customer records.

### C. Required vs optional status

- Required: Name, Mobile, Pest-control problem selection.
- Optional: Email, Message.
- Locality/address and current-location assistance: optional until a separate owner decision sets requiredness; permission must never be compulsory.
- Do not add OTP, payment, appointment booking, photo upload, public customer accounts, tracking, WhatsApp integration or auto-response without separate approval.

### D. Journey acceptance checks (documentation/design)

- All public content is available in Hindi and English with equivalent meaning.
- A customer can identify and select a problem without composing a long description.
- Keyboard and screen-reader users can operate the problem selection and locality controls; focus and errors are visible and associated with fields.
- Location permission is requested only after user action; denial, timeout or unsupported devices have a manual route.
- No fake success state is shown while the form is non-operational.
- No customer record is exposed to the public; Admin Panel is owner-only.
- No unapproved service, coverage, price, guarantee, response-time or treatment claim appears.

**Open gates:** Final bilingual editorial approval; official tehsil/ward source coverage and licensing; map/geocoding provider and processor/data-region decision; exact address-field requiredness; customer-record source/schema and lawful basis; privacy notice/qualified review; authentication/security design and evidence; approved delivery provider/mailbox security; hosting, budget and operations. M-120 does not authorize coding or live personal-data processing.


## 36. M-121 — Detailed location, customer-data and Admin Panel architecture proposal

**Status:** DESIGN PROPOSAL; owner/provider/legal decisions and implementation gates remain open.

### 36.1 Location data lifecycle

Use a versioned, reviewed State → District → Tehsil → Ward catalogue. Preserve authoritative source IDs and parent links; store source/version/checksum, source update date, import date, language aliases only when verified, coverage status and licensing status. Validate parent-child consistency and report missing/ambiguous rows before release. Publish a catalogue version atomically only after source, licence and coverage review; preserve rollback to the previous approved version. A partial or failed import must not replace approved data. Never infer Ward coverage from the existence of local-body records.

Provide manual address entry whenever a hierarchy level is missing, ambiguous or unavailable. Keep locality text separate from map coordinates. Current location is optional and requested only after the user taps the action and sees its purpose. Provider suggestions are editable and must be confirmed by the user. Denial, timeout, unsupported browser, poor accuracy and provider outage must not block enquiry completion. Do not persist raw coordinates by default; no coordinates in logs, URLs or analytics.

### 36.2 Data-domain separation

Keep Enquiry, Customer and Interaction/History as separate conceptual domains. An enquiry does not automatically become a customer record. Customer lookup by name/mobile/address is owner-only, server-side, bounded and paginated. Do not auto-merge fuzzy matches. Display minimal results and require deliberate selection for details. No record import, scraping, contact-book access or live customer schema is approved. A source, purpose, lawful basis, notice, rights process, field inventory and retention/recovery policy must be reviewed before data is stored or imported.

### 36.3 Admin security

One owner account only; no public signup, staff or shared accounts. User ID/password direction is approved, while provisioning/recovery specifics remain open. Passwords must use salted adaptive hashing (Argon2id preferred; scrypt alternative), never plaintext/reversible storage. MFA is recommended for owner review but is not yet an owner decision. Require server-side authorization for every admin API/object, secure HttpOnly/SameSite cookies, session rotation and expiry, logout/revocation, CSRF protection for cookie-authenticated mutations, login/recovery rate limits, non-enumerating errors, HTTPS, restrictive CSP, parameterized queries and secret-store configuration. Recovery must not rely on an assumed email-only reset. Audit security events without recording credentials, tokens, enquiry content, phone, full address, coordinates or search terms.

### 36.4 Failure behavior and test boundary

Missing/ambiguous locality data produces a clear unavailable state and manual fallback. A failed catalogue import preserves the previous approved version. Location denial/outage never blocks manual entry. Customer search distinguishes no match from ambiguous candidates and never merges automatically. Unauthenticated and non-owner requests are denied at the server. Use synthetic data only; test access control, IDOR, session fixation/expiry, CSRF, login abuse, injection, secret/log leakage, backup/restore, deletion/correction, hierarchy integrity and rollback.

### 36.5 Decisions intentionally deferred

Authoritative Tehsil/Ward source coverage and redistribution licence; map/geocoding provider and data region; customer-record source and lawful basis; exact customer schema/matching rules; privacy notice and qualified review; account recovery and MFA; hosting/database provider; retention schedule; backup/restore and operational ownership. These are explicit gates, not assumed defaults. No live processing, import, geolocation, provider call, product implementation or release is authorized.


## 37. M-122 — Verified feasibility of State/District/Tehsil/Ward location hierarchy

The complete official OGD LGD Local Bodies snapshot was audited using scripts/audit_lgd_hierarchy_coverage.py. It contains 3,868 District rows, 13,429 source-labelled Subistrict rows, 335,900 Village rows and **zero Ward rows**. Madhya Pradesh has 384 District, 727 Subistrict and 28,920 Village rows. There are 304,348 Full and 48,849 Partial coverage rows. Repeated entity keys and name variants are retained in the audit rather than silently normalized into a master.

**Design consequence:** The dataset cannot alone satisfy WREQ-GEO-002's complete State → District → Tehsil → Ward selector. Do not rename Village as Ward, assume Subistrict rows are a complete Tehsil master, or infer missing parent IDs. A separate authoritative Ward source and a validated Tehsil master/crosswalk are required. Until they are sourced, licensed and tested, the location selector remains a gated future feature; manual address entry is the safe fallback. Full audit and source checksum are in data/LGD_ADMIN_HIERARCHY_COVERAGE_AUDIT_2026-12-28.json.

**No new owner approval is inferred:** provider/data region, additional source/licence, final labels, map/geocoding processor and public selector activation remain open. No live location request or public location selector is implemented.

## 38. M-125 — Official District/Tehsil acquisition and Ward source discovery

The dedicated Ministry of Panchayati Raj OGD District and Sub-District resources are now imported and independently validated. The 785-row District master and 7,151-row Sub-District master cover 36 States/UTs; every Sub-District row maps to an existing District code with the same State code. Madhya Pradesh has 55 District/435 Sub-District rows; Rajasthan 50/426; Uttar Pradesh 75/350. The complete audit, hashes, missing-label counts and row-date caveat are in data/LGD_ADMIN_DISTRICT_SUBDISTRICT_AUDIT_2026-12-28.json.

**Data freshness caveat:** all 7,151 Sub-District row-level last_updated values are 2024-10-07 even though the OGD API resource metadata updated_date is 2026-12-28. Do not treat the metadata timestamp as a row refresh. Preserve the 3,860 missing local-language Sub-District labels and 37 missing local-language District labels without inventing Hindi translations. These datasets establish a verified code relationship, not necessarily current names/ground truth for public deployment.

**Ward discovery:** official LGD has a dedicated Ward report at https://lgdirectory.gov.in/viewWard.do, but it requires a CAPTCHA and hierarchy/local-body selections. Do not bypass the CAPTCHA or scrape around it. NIC describes NAPIX as an authorized-developer API platform. An OpenForge LGD integration reference lists /wards/v1/page/{} under the NAPIX base URL and requires client ID/secret; no NAPIX credentials are configured here, and the route/schema has not been directly verified with the publisher. No Ward dataset has been imported and no official Ward count is verified. No CAPTCHA bypass, Ward scraping or Ward import is authorized or performed. Obtain authorized NAPIX access or an approved official export, then verify coverage, parent IDs, versioning and terms before using Ward data.

**Design consequence:** the location architecture may use the dedicated OGD District/Sub-District sources as a reference candidate after freshness/language review; Ward remains a separate hard gate. The public selector must not appear complete until Ward data is acquired, validated and licensed. Manual locality/address entry remains available. No public location selector, live geolocation or service-coverage claim is implemented.

## 39. M-126 — Reconciled bilingual Release-1 copy and information architecture proposal

**Status:** RECOMMENDED DRAFT FOR OWNER EDITORIAL REVIEW — NOT FINAL COPY APPROVAL, NOT PUBLISHED. The owner has already selected Hindi and English under DEC-BBE-016; this milestone does not ask the owner to repeat that decision.

### 39.1 Proposed Release-1 information architecture

Keep exactly the three owner-approved public areas from DEC-BBE-011:
1. Contact — contact details and the approved six-field enquiry-form presence.
2. Address — the exact supplied Morena head-office address.
3. Previous Work / Work Record — only genuine evidence-backed items; otherwise the approved empty/withheld state.

**Recommended layout (proposal, not an owner decision):** one responsive page with three clearly labelled sections and simple in-page navigation. Header contains a plain-text BI-BUGS identity and a visible Hindi / English language control. The language control must not imply a default language; the default/switcher persistence and URL behavior remain open. On mobile, stack content vertically and keep the contact methods easy to reach. Use semantic landmarks, visible focus, labelled controls and readable contrast. No logo is invented; no extra Home, About, Services, Service Areas, FAQ, staff portal, booking or payment page is added.

### 39.2 Recommended English copy

**Identity:** BI-BUGS Pest Control Services Pvt Ltd

**Contact — heading:** Contact

**Contact — body:** For enquiries, contact BI-BUGS Pest Control Services using the phone numbers or email below.

**Phone:** 7049967806

**Phone:** 7869120139

**Email:** bibugspest24@gmail.com

**Address — heading:** Head Office

**Address — body:** Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001.

**Previous Work — heading:** Previous Work

**Previous Work — empty-state copy:** Work records will be displayed here only after they have been verified and approved for publication.

### 39.3 Recommended Hindi copy

**व्यावसायिक पहचान:** BI-BUGS Pest Control Services Pvt Ltd

**संपर्क — शीर्षक:** संपर्क करें

**संपर्क — विवरण:** पूछताछ के लिए नीचे दिए गए फोन नंबर या ईमेल पर BI-BUGS Pest Control Services से संपर्क करें।

**फोन:** 7049967806

**फोन:** 7869120139

**ईमेल:** bibugspest24@gmail.com

**पता — शीर्षक:** मुख्य कार्यालय

**पता — विवरण:** Near Railway Station, Manohar Nagar, Tussi Pura, Morena, Madhya Pradesh 476001.

**पूर्व कार्य — शीर्षक:** पूर्व कार्य

**पूर्व कार्य — खाली-अवस्था संदेश:** कार्य रिकॉर्ड की जाँच और प्रकाशन की अनुमति मिलने के बाद ही उन्हें यहाँ दिखाया जाएगा।

### 39.4 Enquiry form presentation boundary

The Contact section includes the six owner-approved fields and requiredness from DEC-BBE-014/-015, as amended by DEC-BBE-017. Use the approved Name/mobile/Email/Message/problem-choice rules reconciled in Section 31. The locality hierarchy is State → District → Tehsil → Ward, but M-125 confirms that Ward data is not yet acquired; manual address entry must remain available. The form may be presented as a design, but the submit action must remain non-operational until WREQ-DATA-001, privacy/legal review, provider/mailbox security and end-to-end synthetic tests pass. Do not show a fake success message. Keep phone/email contact visible as the available route while submission is disabled.

### 39.5 Copy and layout acceptance checks

- English and Hindi communicate equivalent facts and do not add claims in either language.
- Phone numbers, email, legal/display identity and postal address match the owner-supplied values exactly.
- No unverified service, service availability, geographic coverage, price, guarantee, certification, opening hours, emergency or response-time claim appears.
- Previous Work is empty/withheld until genuine evidence and publication permission exist.
- The language control is keyboard accessible; no default language or persistence behavior is assumed before approval.
- Contact form requiredness follows DEC-BBE-015 and validation direction follows DEC-BBE-017; no live submission or success state exists before gates pass.
- The Ward hierarchy never pretends to be complete; manual fallback remains usable.
- The page contains only the three DEC-BBE-011 public areas.

**Still requiring owner review:** exact bilingual wording and CTA; whether the one-page anchor layout is accepted; language-control presentation/default/persistence; final typography/colour/brand assets if any are supplied; final empty-state wording. This proposal is a ready review draft, not a silent owner approval.

## 40. M-127 — Owner-only Customer/Enquiry logical data model proposal

Specification 09 Section 89 defines a proposed logical model separating Enquiry, Customer, CustomerInteraction, owner account/session, delivery metadata, location reference versions and minimal audit events. Specification 23 Section 20 reserves proposed DATA-0001–DATA-0012 identifiers; the verified application database inventory remains empty.

The critical rule is that an Enquiry does not automatically become a Customer. Previous-customer lookup is owner-only, server-side, bounded and paginated. Mobile exact search may use a keyed HMAC index after key-management review; name/address matching is proposed as bounded application-layer matching for an initially low-volume dataset. No plaintext PII search index, automatic fuzzy merge, customer import or free-text notes store is approved.

Physical schema creation is blocked by WREQ-DATA-001 privacy/legal review, customer source/lawful basis, provider/data-region, MFA/recovery, retention/backup/RPO/RTO and search-leakage decisions. No live database or customer processing is implemented.

## 41. M-128 — Enquiry delivery and failure-recovery decision record

Security Specification 15 Section 92 defines a proposed state machine distinguishing validation rejection, not sent, provider accepted, provider rejected, delivery unknown, provider-reported delivered and bounced/failed. Provider acceptance is not proof of owner receipt or reading. An ambiguous timeout must not trigger automatic retry unless documented idempotency or provider status reconciliation proves retry safety. No PII-based deduplication, silent discard, durable queue or browser storage is proposed.

Option A remains a candidate, not an owner selection. Provider identity, processor terms, region, API semantics, idempotency, bounce events, mailbox security and sender-domain DNS authentication remain unverified. The only fallback contacts are the two owner-supplied phone numbers. See WREQ-DATA-001 and Testing Specification 18 Section 89.21. No live collection/transmission is authorized.


## 42. M-129 — Consolidated Phase 2 gate register (2026-12-28)

Specification 37 is now the single operational index of 15 remaining gates. It separates owner decisions already made (DEC-BBE-009–017) from decisions/evidence still required, qualified privacy/legal review, provider/publisher dependencies and work that can be completed internally. It also distinguishes hard release blockers from capabilities safely deferred by keeping them out of Release 1: Previous Work may remain empty; the public location selector/map assistance may be withheld with manual address entry; customer history may remain unavailable without a live customer store.

No prior owner decision is reopened. The gate register does not select a provider, data region, lawful basis, map provider, Ward source, hosting, mailbox configuration or retention schedule. It preserves the non-operational form boundary and records that M-117 was historically NOT READY FOR EXIT; M-130 supersedes that status and marks the technical baseline READY FOR OWNER ACCEPTANCE. See `37_PHASE2_GATE_REGISTER.md`.


## 43. M-130 — Detailed enquiry validation, error and abuse-control contract

Specification 31 Section 43 is the canonical deterministic contract for field normalization, validation order, synthetic negative cases N-01–N-20, form states and accessibility. It preserves all explicit DEC-BBE-014/-015/-017 rules. The optional “Other detail” remains excluded unless separately accepted. Proposed Email maximum 254, request body 16 KiB and 5 attempts / 10 minutes are engineering test proposals only, not owner-approved production thresholds. No live endpoint or personal-data processing is authorized.

## 44. M-130 — Phase 2 exit boundary and later-phase dependency map

Phase 2 closes the requirements-discovery deliverable, not provider procurement, qualified legal review, implementation, live processing or production. Specification 31 Section 44 maps each requirement domain to its Phase 2 deliverable and the later phase where external evidence/runtime approval belongs. This corrects the over-broad interpretation in earlier gate summaries that made every production gate a Phase 2 blocker. All dependencies remain visible and mandatory before their affected feature is activated.

**Baseline acceptance evidence:** all 18 WREQ definitions; DEC-BBE-001–017 reconciliation; OI-00/OI-01–OI-11 dispositions; Release-1 scope/exclusions; journeys/failure paths; conceptual data/source boundaries; security/privacy/operations requirements; measurable acceptance criteria; source exception register; contradiction audit; and explicit owner acceptance of this requirements baseline.

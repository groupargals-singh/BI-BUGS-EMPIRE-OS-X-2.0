# BI-BUGS Location Reference Data

**Catalogue:** `BBE-LOCATION-REFERENCE-DATA-001`  
**Snapshots:** direct LGD portal hierarchy refreshed 2026-12-25 (770 districts); dedicated official OGD District/Sub-District resources refreshed 2026-12-28 (785 districts / 7,151 sub-districts); LGD ULB/coverage source reports dated 2026-12-08; UN M49 and GeoNames snapshots retained from 2026-11-22. UTC timestamps and SHA-256 checksums are in the manifests.
**Purpose:** reference datasets for a future searchable location selector. These files do not enable locations for BI-BUGS service delivery and do not prove service coverage.

## Files

| File | Contents | Record count / status |
|---|---|---:|
| `INDIA_LGD_STATES_DISTRICTS.json` | Current Government of India Local Government Directory States/UTs and district hierarchy, stable LGD codes and local-language district names | 36 States/UTs (28 States + 8 UTs), 770 districts (direct LGD refresh 2026-12-25) |
| `LGD_URBAN_LOCAL_BODIES_08Dec2026.csv.gz` | Archived LGD ULB master report: local-body codes, names, local names, type codes and state identifiers | 5,050 ULB master rows |
| `LGD_STATEWISE_ULBS_COVERAGE_08Dec2026.csv.gz` | Archived LGD ULB-to-land-region coverage rows, including district, subdistrict and village identifiers | 35,416 coverage rows |
| `LGD_ULB_DISTRICT_CROSSWALK_08Dec2026.csv.gz` | Deduplicated ULB-to-district associations joined to current direct LGD district hierarchy; exception statuses retained | 5,136 ULB/district pairs |
| `LGD_ULB_RECONCILIATION_AUDIT_08Dec2026.json` | Reconciliation metrics and explicit unresolved exceptions | 12 district codes / 92 coverage rows unresolved; 29 current official districts have no ULB coverage row in this snapshot; 60 coverage-only ULB codes; 12 master-only ULB codes |
| `LGD_ULB_SOURCE_SNAPSHOT_MANIFEST.json` | Source archive URLs, SHA-256 checksums, output checksums, source limitations and counts | 2 pinned source archives + 4 derived outputs |
| `UN_M49_COUNTRY_AREA_CATALOGUE.csv` | UN Statistics Division country-or-area names, M49 codes and ISO alpha-2/alpha-3 codes | 248 country/area entries; 247 International entries after India is separated into the domestic selector |
| `INDIA_POPULATED_PLACES.tsv.gz` | GeoNames India populated-place search index with GeoNames IDs, names, coordinates, feature codes, admin codes, and cautious LGD state/district crosswalk fields | 549,031 active populated-place records |
| `LOCATION_CROSSWALK_GAP_AUDIT.csv` | Unmatched GeoNames place records grouped into 265 unresolved admin2 review groups | 119,416 place records; no district IDs inferred |
| `LOCATION_CROSSWALK_CANDIDATES.csv` | Historical strict exact-match suggestions against the 770-district direct LGD portal snapshot; suggestions are not assigned mappings | 48 unique candidates; 217 groups without exact candidates; zero ambiguous groups |
| `LGD_OGD_DISTRICTS_CROSSWALK_REFERENCE_2026-12-28.json` | Versioned 785-district direct OGD reference used for the refreshed GeoNames review | 785 unique district codes; 36 States/UTs; source checksum pinned |
| `LOCATION_CROSSWALK_CANDIDATES_OGD_2026-12-28.csv` | Exact normalized State/UT + district-name suggestions against the 2026-12-28 OGD District source | 78 unique candidates; 187 groups without exact candidates; zero ambiguous groups |
| `LOCATION_CROSSWALK_FUZZY_REVIEW_OGD_2026-12-28.csv` | Versioned fuzzy triage against the 785-district OGD reference; candidates remain unassigned | 78 exact; 30 high-similarity; 35 possible; 122 weak/no-match |
| `LGD_GEOLOCATION_EXCEPTION_REVIEW_REGISTER_2026-12-26.csv` | Consolidated row-level review inventory for ULB, district and GeoNames exceptions; no codes or names automatically assigned | 577 review items across 8 categories |
| `LOCATION_DATA_SOURCE_MANIFEST.json` | Sources, retrieval timestamp, record counts, source archive checksum, output checksums, license and use boundaries | One manifest |

## Sources and attribution

1. **Local Government Directory (LGD), Ministry of Panchayati Raj, Government of India:** [LGD portal](https://lgdirectory.gov.in/) and [OGD catalogue](https://www.data.gov.in/catalog/local-government-directory-lgd). The State/UT and district hierarchy was fetched directly from the LGD public directory on 2026-12-25 (36 States/UTs, 770 districts). The OGD Local Bodies resource is [published here](https://data.gov.in/resource/local-government-directory-lgd-local-bodies) and is described as monthly updated. Consult the Government Open Data License-India and LGD/OGD source terms before redistribution or public display.
2. **United Nations Statistics Division, M49:** [Country or Area Codes for Statistical Use](https://unstats.un.org/unsd/methodology/m49/overview/). This is a country-*or-area* statistical list, not a declaration of sovereignty. It includes territories and other areas; the file retains the UN's names and M49/ISO identifiers.
3. **GeoNames:** [India country extract](https://download.geonames.org/export/dump/IN.zip), [download and terms](https://www.geonames.org/export/), and [about/data model](https://www.geonames.org/about.html). The data is licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**. Attribution: “GeoNames” with a link to https://www.geonames.org/. The source describes the data as-is, without warranty of accuracy, timeliness or completeness.

4. **LGD ULB source-report archive:** [ramSeraph/opendata LGD archives](https://ramseraph.github.io/opendata/lgd/archives/) and [source repository](https://github.com/ramSeraph/opendata). The pinned 2026-12-08 ULB master and statewise ULB coverage CSV archives are third-party archived copies of LGD source reports, not a direct OGD download. Archive and extracted-output SHA-256 values are recorded in `LGD_ULB_SOURCE_SNAPSHOT_MANIFEST.json`. Verify current ULB records directly with LGD/OGD before operational use; archive redistribution terms require review before public-facing use.

## Interpretation and limitations

- The GeoNames file is a **populated-place search index**, not a city-only register. It includes cities, towns, villages, localities and other populated-place feature types. The feature code is retained so the application can distinguish administrative seats from generic populated places; do not label every row a city.
- The index contains 549,031 active `PPL*` feature records. 548,995 have an LGD State/UT crosswalk; 429,615 have an LGD district crosswalk. Where a crosswalk is absent or names do not match confidently, the LGD code remains blank. Do not guess a parent district.
- GeoNames place coordinates are source data, not verified BI-BUGS branch pins, service locations, customer locations or route directions.
- LGD State/UT and district records are the authoritative India administrative hierarchy in this snapshot. The GeoNames index supplements them with broad place-name search. It is not a replacement for LGD urban local body lists or official municipal boundaries.
- The ULB master snapshot contains 5,050 unique local-body codes; the coverage report contains 35,416 rows and 5,136 distinct ULB/district pairs. The 5,136 pairs are coverage associations, not a claim that each ULB is confined to one district or that each associated village is a separate city.
- Reconciliation against the direct 2026-12-25 LGD district hierarchy found 12 district codes in the 2026-12-08 ULB coverage archive that are not present in the current 770-district hierarchy (92 coverage rows). They remain unresolved; no substitute code is inferred. A further 29 current official districts have no coverage row in this snapshot (this does not prove no ULB exists there). There are also 60 coverage ULB codes absent from the ULB master and 12 master ULBs without coverage rows. See `LGD_ULB_RECONCILIATION_AUDIT_08Dec2026.json`.
- The UN M49 file uses the label “Country or Area”; it does not decide sovereignty or BI-BUGS operations.
- Every imported location remains `INACTIVE` unless separately selected in `LOCATION_AREA_REGISTER.json`. Owner-selected active areas do not prove any pest-control service is available there.
- Service availability remains a per-service, per-area evidence and approval gate. No national or international operational coverage is asserted.
- No browser geolocation, customer exact-address collection, map pin, or website selector implementation is authorized by these reference files.

## Validation and refresh

Run from repository root:

```bash
python scripts/validate_location_catalogue.py --strict
python scripts/validate_lgd_ulb_reference.py --strict
```

To refresh the source snapshots and rebuild the files:

```bash
python scripts/import_location_reference_data.py
python scripts/import_lgd_ulb_reference_data.py
python scripts/validate_location_catalogue.py --strict
python scripts/validate_lgd_ulb_reference.py --strict
python scripts/validate_lgd_ulb_reference.py --strict
```

The ULB archive importer requires the `7zz` command (Termux package `7zip`). Refreshes are explicit repository changes. Review source updates, row-count changes, code changes, crosswalk drift and license/source notices before committing. Do not run an unattended import that silently changes public customer choices.

## Unmatched district crosswalk review inventory

`LOCATION_CROSSWALK_GAP_AUDIT.csv` is a reproducible review inventory generated by `scripts/audit_location_crosswalk_gaps.py`. In the current GeoNames snapshot it groups 119,416 records without an LGD district ID into 265 GeoNames admin2 combinations (119,380 state-only and 36 without a state crosswalk). It intentionally does not suggest or assign LGD districts. GeoNames admin2 codes are not LGD codes; every group remains unresolved until a source-backed crosswalk is independently verified.


## Candidate crosswalk review inventory

`LOCATION_CROSSWALK_CANDIDATES.csv` is generated by `scripts/suggest_geonames_lgd_crosswalk_candidates.py`. It compares the 265 unmatched GeoNames admin2 groups with current LGD district names using strict normalized exact matching on both State/UT and district name. The current snapshot yields 48 unique exact candidates and 217 groups with no exact candidate. Candidate IDs are suggestions only and are never written into the GeoNames source file; all 119,416 source place rows remain without an assigned LGD district code until independently verified.


## Official OGD LGD Local Bodies API

The Ministry of Panchayati Raj resource [LGD - Local Bodies](https://www.data.gov.in/resource/local-government-directory-lgd-local-bodies) exposes resource UUID 1a6c26ed-d67c-40ea-aa20-d38d35f341a5 through the OGD API. The complete 353,197-row snapshot was retrieved on 2026-12-26 from 36 pages; source updated_date was 2026-12-26T06:03:00Z. It contains 15 fields including localBodyCode, localBodyTypeName, entityCode, entityType and coverageType. This is a mixed local-government dataset, not a 353,197-row urban-local-body list; rural and urban local-body types must be separated before comparison.

The full snapshot is stored as `LGD_OGD_LOCAL_BODIES_API.csv.gz` with SHA-256 in `LGD_OGD_LOCAL_BODIES_API_MANIFEST.json`. The API key was supplied only through DATA_GOV_IN_API_KEY and was not stored or printed. The reproducible importer is scripts/import_official_ogd_lgd_local_bodies.py; it writes only a complete gzip CSV plus manifest, reports page progress, and discards partial downloads. Never commit the key or place it in frontend code.

### OGD licence and attribution boundary

The Government Open Data License-India generally permits lawful commercial and non-commercial use, adaptation and publication of shareable, non-sensitive OGD data, subject to its conditions. However, OGD Terms of Use say the licence metadata on each individual resource governs unless otherwise noted. At minimum, publish the data provider, source URL/URI and licence; do not imply government endorsement; respect the no-warranty and continuity clauses; and do not reuse excluded personal/sensitive data, unauthorized material, provider logos, crests or official symbols under this licence. The resource page footer links to GODL-India, but the dynamically rendered individual resource record did not expose a complete licence metadata field in this review, and the imported API fields do not include licence metadata. Therefore resource-specific permission is still conditional; do not publicly redistribute the snapshot until that metadata is captured or the publisher confirms the applicable licence. Direct LGD portal downloads and third-party archive bundles have separate unresolved terms.

Suggested attribution: Ministry of Panchayati Raj, Government of India, Local Government Directory (LGD) - Local Bodies, Open Government Data Platform India, resource UUID 1a6c26ed-d67c-40ea-aa20-d38d35f341a5, retrieved [date], published under Government Open Data License-India: https://www.meity.gov.in/static/uploads/2024/02/Gazette-Notification_OpenDataLicense_13.02.2017.pdf.


### Official OGD urban ULB extraction and reconciliation — 2026-12-26 (M-084)

`scripts/build_official_ogd_ulb_reference.py` filters the complete mixed OGD snapshot using this explicit urban type allowlist: Town Panchayat, Municipality, Municipal Corporations, Notified Area Council, Town Municipal Council, City Municipal Council and NCT Municipal Council. It builds `LGD_OGD_URBAN_LOCAL_BODIES_2026-12-26.csv.gz` (one row per 5,048 unique localBodyCode), `LGD_OGD_URBAN_LOCAL_BODY_COVERAGE_2026-12-26.csv.gz` (11,083 source coverage rows), and `LGD_OGD_URBAN_ULB_RECONCILIATION_2026-12-26.json`.

The official source contains 11,083 rows across those urban types and 5,048 unique codes. Seventy-four codes have multiple urban type labels and 29 have multiple English-name variants; these variants are preserved and flagged `REVIEW_REQUIRED`, not silently resolved. No State assignment conflicts were found. The 2026-12-08 archived source snapshot has 5,050 unique codes: 4,978 overlap, 72 appear only in the archive, and 70 only in the 2026-12-26 OGD snapshot; 31 matched codes have English-name differences. These are snapshot differences requiring review, not presumed additions/deletions.

The coverage rows retain their source entityCode/entityType/coverageType fields. They are not converted into district IDs, municipal boundaries or BI-BUGS service areas. This reference does not activate any service location. Four focused tests cover urban filtering, code deduplication, conflict retention, coverage preservation and checksum rejection.

### District-code crosswalk and GeoNames review tooling — 2026-12-26 (M-085)

`scripts/audit_official_ogd_district_crosswalk.py` compares only OGD urban coverage rows with `entityType=District` against current LGD district codes. It found 3,151 rows, 679 unique codes, 662 codes present in LGD (643 normalized name/State matches and 19 same-code name/State variants), 17 codes absent from the current hierarchy, and 8 codes with multiple source descriptors. The audit JSON preserves all exceptions. No absent code is mapped by name.

`scripts/suggest_geonames_lgd_fuzzy_review.py` supplements the exact candidate inventory with review-only fuzzy triage: 48 exact candidates, 31 high-similarity, 41 possible-similarity and 145 weak/no-match groups. It stores a top candidate, runner-up and score gap, but does not assign any LGD ID. Human/authoritative verification is mandatory; fuzzy similarity is not proof of geographic identity.


### Consolidated location exception register — 2026-12-26 (M-088)

`LGD_GEOLOCATION_EXCEPTION_REVIEW_REGISTER_2026-12-26.csv` consolidates the existing source-derived exception inventories into 577 individually keyed review rows: 74 ULB type variants, 29 ULB name variants, 72 archive-only codes, 70 OGD-only codes, 31 matched-code name differences, 17 OGD District codes absent from the current LGD hierarchy, 19 same-code district name/State variants, and all 265 GeoNames admin2 crosswalk groups. Each row states the evidence required for disposition. All rows remain `UNRESOLVED_REVIEW_ONLY`; the disposition is explicitly `NO AUTOMATIC CODE OR NAME CHANGE`. This register improves traceability and review handling; it does not resolve source identity, license rights, district history, or BI-BUGS service coverage.


### Source-specific public redistribution gate — M-089

The OGD platform's general GODL-India text permits reuse of shareable, non-sensitive data subject to attribution, non-endorsement, no-warranty/continuity and exclusions. Its Terms of Use explicitly defer to the licence metadata element on each individual resource. The API snapshot's 15 data fields do not contain that metadata field, and the rendered resource page did not expose the complete resource metadata during the review. Therefore the current decision is conditional, not a blanket public redistribution approval. The direct LGD hierarchy export and third-party 2026-12-08 ULB archive have separate source terms that remain unconfirmed. See Specification 35 Section 15. Internal validation may continue; public redistribution/hosting is blocked until the applicable rights are confirmed.

## M-122 hierarchy-level audit (2026-12-28)

LGD_ADMIN_HIERARCHY_COVERAGE_AUDIT_2026-12-28.json is a reproducible read-only audit of the pinned 353,197-row official OGD LGD Local Bodies API snapshot. It verifies the source SHA-256 against LGD_OGD_LOCAL_BODIES_API_MANIFEST.json and records entityType/coverageType counts, source update-date span, repeated-key/name-variant counts, Madhya Pradesh subset and all 577 unresolved exception-register rows. It finds 3,868 District, 13,429 Subistrict, 335,900 Village and zero Ward rows. Village is not Ward. The snapshot is not a complete canonical four-level administrative hierarchy. Regenerate with python scripts/audit_lgd_hierarchy_coverage.py; verify with python -m unittest testing.test_audit_lgd_hierarchy_coverage -v. No source rows or IDs are modified or inferred.

## M-125 dedicated LGD District and Sub-District snapshots (2026-12-28)

- LGD_OGD_LGD_DISTRICTS_2026-12-28.csv.gz and its manifest: 785 records, resource UUID 37231365-78ba-44d5-ac22-3deec40b9197.
- LGD_OGD_LGD_SUBDISTRICTS_2026-12-28.csv.gz and its manifest: 7,151 records, resource UUID 6be51a29-876a-403a-a6da-42fde795e751.
- Regenerate using scripts/import_official_ogd_lgd_districts.py and scripts/import_official_ogd_lgd_subdistricts.py after setting DATA_GOV_IN_API_KEY in the environment. The key is never stored/printed.
- Validate using scripts/validate_official_ogd_lgd_admin_hierarchy.py; evidence is LGD_ADMIN_DISTRICT_SUBDISTRICT_AUDIT_2026-12-28.json.
- All Sub-District row-level last_updated values are 2024-10-07 despite the OGD resource updated_date 2026-12-28; 3,860 local-language subdistrict labels are blank. Do not infer freshness or Hindi names.
- Ward data is not part of these two snapshots. See Specification 35 Section 17 for the official LGD Ward report and NAPIX access boundary.


## M-134 refreshed GeoNames crosswalk review against current OGD Districts (2026-12-28)

The earlier exact/fuzzy candidate files used the 770-district direct LGD portal reference refreshed 2026-12-25. M-125 separately acquired the dedicated official OGD District resource with 785 unique district codes across 36 States/UTs, updated 2026-12-28T03:00:23Z. To prevent the older and newer sources from being silently mixed, M-134 creates a separately versioned crosswalk reference and review outputs:

- `LGD_OGD_DISTRICTS_CROSSWALK_REFERENCE_2026-12-28.json` — source-checksum-pinned normalized reference derived from the 785-row OGD District snapshot.
- `LOCATION_CROSSWALK_CANDIDATES_OGD_2026-12-28.csv` — 78 unique exact normalized State/name candidates, 187 without exact candidates, zero ambiguous.
- `LOCATION_CROSSWALK_FUZZY_REVIEW_OGD_2026-12-28.csv` — 78 exact candidates, 30 high-similarity, 35 possible-similarity and 122 weak/no-match groups.
- Rebuild with `python scripts/build_official_ogd_district_crosswalk_review.py`.

**Critical boundary:** These are review candidates only. No LGD district code is assigned to any GeoNames source row, no existing snapshot is overwritten, and all 119,416 GeoNames place records lacking a district crosswalk remain unassigned. The 577-row consolidated exception register also remains unresolved; M-134 updates only the 265 GeoNames review group's candidate evidence. Independent source-backed verification is still required before changing any canonical mapping.

# BI-BUGS EMPIRE OS-X 2.0
# MASTER SPECIFICATION — 35
# LOCATION CATALOGUE AND COVERAGE GOVERNANCE

**Specification ID:** BBEOSX-MS-35
**Specification status:** DRAFT FOR REVIEW — OWNER SELECTIONS CAPTURED; DATASET AND IMPLEMENTATION GATES OPEN
**Implementation status:** PARTIAL — OWNER-AREA REGISTER AND READ-ONLY VALIDATOR CREATED; WEBSITE SELECTOR NOT IMPLEMENTED
**Testing status:** UNIT TESTS EXECUTED — SEE PROJECT PROGRESS
**Production status:** NOT RELEASED — NO LIVE LOCATION SELECTOR OR SERVICE COVERAGE CLAIM
**Authority:** `00_MASTER_INDEX.md` and `02_ENGINEERING_CONSTITUTION.md`
**Related:** `31_WEBSITE_REQUIREMENTS.md`, `32_WEBSITE_DISCOVERY_WORKBOOK.md`, `15_SECURITY.md`, `18_TESTING.md`, `29_RELEASE_PROCESS.md`, `LOCATION_AREA_REGISTER.json`, `99_PROJECT_PROGRESS.md`

---

## 1. Purpose and scope

Define the controlled location model for the BI-BUGS website. It separates (a) the geographic choices a visitor may select, (b) areas the owner has selected as active in the website's area register, and (c) locations where a particular pest-control service has independently verified operational coverage. These are three different states and must never be conflated.

This is a BI-BUGS pest-control website requirement, not a generic geography product or a claim of nationwide/international operations.

## 2. Selector scope

**Release-1 deferral:** DEC-BBE-011 / WREQ-WEB-001 limits the first release to Contact, supplied Address and evidence-backed Previous Work / Work Record. The India/International selector and owner-selected areas recorded below remain approved future-scope reference data only; do not implement or publish a separate Service Areas selector in release 1.

- India selector: all Indian States and Union Territories and their cities, searchable/selectable through a hierarchical State/UT → district → city experience where authoritative data supports those levels.
- International / World: a separate option and country selector; do not mix country choices into the Indian State/UT list.
- All geographic locations outside the current owner-selected active list remain selectable/searchable but default to `INACTIVE` for BI-BUGS area-selection purposes.
- The current owner-selected district list is held in `LOCATION_AREA_REGISTER.json`; do not copy it into independent competing lists.
- The selector dataset must use stable geographic identifiers, parent identifiers, official display names, source, source version/effective date, and a documented update process. Do not invent missing districts, cities, boundaries, or IDs.
### 2.1 Imported reference-data snapshot — refreshed 2026-12-25

The versioned reference datasets are stored under `data/` and described in `data/README.md` and `data/LOCATION_DATA_SOURCE_MANIFEST.json`:

- **India administrative hierarchy:** the Government of India Local Government Directory (LGD) snapshot contains 36 States/UTs (28 States + 8 UTs) and 770 districts, with LGD codes and district local-language names. This is the primary administrative hierarchy.
- **International selector:** UN Statistics Division M49 provides 248 country-or-area entries; 247 are in the International selector after India is separated into the domestic selector. The UN list includes territories/areas and is not a sovereignty classification.
- **City/town/locality search:** GeoNames India extract provides 549,031 active populated-place records, including cities, towns, villages, localities and other populated-place types. It is a broad search index, not a city-only official municipal register. 548,995 records have an LGD State/UT crosswalk and 429,615 have a district crosswalk; unmatched crosswalk fields remain blank rather than guessed.
- **Urban Local Bodies:** A pinned 2026-12-08 source-derived LGD ULB master and statewise coverage snapshot has now been imported. It contains 5,050 ULB master records, 35,416 land-region coverage rows and 5,136 deduplicated ULB/district associations. It is a third-party archive of LGD source reports, not a direct OGD download; 12 district codes (92 coverage rows) do not exist in the current direct LGD 770-district hierarchy and remain unresolved; 29 current official districts have no coverage row in this source snapshot. Sixty coverage-only ULB codes and 12 master-only ULB codes are retained as exceptions. This does not complete the official municipal-city cross-check against GeoNames or prove BI-BUGS coverage. Owner approval of final labels/selector behavior remains open.

Source attribution, licensing notes, source limits, retrieval timestamp and SHA-256 checksums are in the manifest and data README. The importer and strict validator are reproducible from the repository root.

## 3. Owner-selected active areas — current register

The owner-selected set currently contains **25 districts**:

- Madhya Pradesh: all districts in selected divisions Chambal (3), Gwalior (5), Bhopal (5), and Indore (8): **21 districts**.
- Rajasthan: Jaipur, Jaisalmer, Dholpur: **3 districts**.
- Uttar Pradesh: Agra: **1 district**.

The canonical list and IDs are in `LOCATION_AREA_REGISTER.json`. This is an owner-area selection only. All remaining Indian and international locations remain inactive until the owner explicitly changes the register.

## 4. Three-state separation

| Layer | Meaning | Example status | May assert service available? |
|---|---|---|---|
| Selector catalogue | A place can be found/selected | `SELECTABLE` | No |
| Owner area selection | Owner selected the place as an active area in the website | `ACTIVE_OWNER_SELECTED` / `INACTIVE` | No |
| Per-service coverage | A named service has verified capability and coverage there | `CONFIRMED` only after evidence and approvals | Only after every publication gate passes |

A selected district must not automatically activate all 113 candidate catalogue services. Per-service coverage requires evidence, compliance/safety review, owner service approval, and public-content approval. Until then, service availability is `UNVERIFIED` and public claims are blocked.

## 5. Data provenance and change control

- Use authoritative government administrative-boundary sources for India and reputable maintained country datasets for international country lists.
- Store source name, source URL, retrieval date, dataset version/effective date, license/usage constraints, and checksum for each imported dataset.
- Preserve stable source codes where available; do not use translated display names as primary keys.
- Record administrative reorganizations as versioned changes; do not silently remap historic enquiries or owner-selected areas.
- Owner activation/deactivation requires an attributable owner instruction and a reviewed register change.
- Do not enable browser geolocation or collect a customer's exact address merely because a geographic selector exists; OI-04/OI-05 and privacy/security approval remain required.

## 6. Validation tooling

Run both owner-area and imported-reference-data validators:

```bash
python scripts/validate_location_register.py --strict
python scripts/validate_location_catalogue.py --strict
python scripts/validate_lgd_ulb_reference.py --strict
```

To explicitly refresh source snapshots, then validate:

```bash
python scripts/import_location_reference_data.py
python scripts/import_lgd_ulb_reference_data.py
python scripts/validate_location_catalogue.py --strict
python scripts/validate_lgd_ulb_reference.py --strict
python scripts/validate_lgd_ulb_reference.py --strict
```

Refresh is a reviewed repository change, not an unattended production sync.

The validator checks the 4 selected Madhya Pradesh divisions, their 21 districts, the 4 additional selected districts, unique IDs, the 25-district total, separate India/International selector scope, inactive-by-default behavior, and the prohibition on treating active-area selection as service availability. It does not validate the completeness of the all-India/world catalogue, geocode addresses, prove operational coverage, or implement a website selector.

## 7. Acceptance criteria

- [x] Current owner-selected divisions and districts represented in one canonical machine-readable register.
- [x] India and International selector scopes represented separately.
- [x] Unselected locations default inactive while remaining selectable.
- [x] Active-area selection separated from per-service availability.
- [x] Read-only validator and unit tests cover missing/duplicate areas and unsafe status conflation.
- [x] Official India States/UTs and district hierarchy imported from LGD (36 States/UTs, 770 districts), versioned and strictly validated.
- [x] International UN M49 country-or-area catalogue imported (248 total; 247 International after India is separated), with M49 and ISO identifiers.
- [x] Broad India populated-place search index imported from GeoNames (549,031 active records) with CC BY 4.0 attribution and explicit limitations; this is not a city-only official list.
- [x] A pinned LGD ULB master and district-coverage snapshot imported; 5,050 master records and 35,416 coverage rows reconciled to the current direct LGD district hierarchy with explicit exceptions and checksums.
- [x] Direct official OGD LGD Local Bodies API snapshot independently retrieved (353,197/353,197 rows), checksum-pinned and reconciled by source type.
- [ ] Third-party archive provenance/redistribution terms confirmed before any public redistribution of archive-derived data.
- [ ] ULB/municipal coverage cross-checked against the broad populated-place index; unresolved district codes and unmatched ULB records resolved from current official evidence.
- [ ] All unmatched place-to-district crosswalks reviewed where the application requires a district parent; do not infer missing mappings.
- [ ] Owner approves final location labels and selector behavior.
- [ ] Approved service-by-district coverage records exist before public availability claims.
- [ ] Frontend selector is implemented and tested only after Documentation Phase acceptance.

## 8. Current lifecycle boundary

The owner-area register, imported reference datasets and validators are documentation/data artifacts. They are not a live selector, geocoder, map, branch locator, routing service, or proof that BI-BUGS provides any specific service in the selected districts. GeoNames is an as-is broad place-name index and must not be represented as official city boundaries. Documentation Phase 1 was formally accepted and closed under DEC-BBE-013. Product coding remains gated by applicable Phase 2 detailed requirements and architecture/security approvals.


## 9. Official LGD Urban Local Body source follow-up — 2026-12-25

The official Open Government Data Platform India exposes the Ministry of Panchayati Raj resource “Local Government Directory (LGD) — Local Bodies” at:

- https://data.gov.in/resource/local-government-directory-lgd-local-bodies
- LGD catalogue: https://data.gov.in/catalog/local-government-directory-lgd
- Ministry of Panchayati Raj LGD portal: https://lgdirectory.gov.in/

The OGD resource metadata identifies a monthly updated Local Bodies dataset and lists `stateCode`, `stateNameEnglish` and `localBodyCode`. The official LGD public directory was queried directly on 2026-12-25 for the current State/UT and district hierarchy (36 States/UTs, 770 districts).

**ULB source acquisition:** A pinned 2026-12-08 source-report archive from `ramSeraph/opendata` was retrieved, SHA-256 checked, extracted and imported. This is explicitly a third-party archive of LGD source reports, not a direct data.gov.in download. The raw archives, source URLs, checksums, extracted compressed CSVs and output checksums are retained in `data/source_archives/lgd_2026_12_08/` and `data/LGD_ULB_SOURCE_SNAPSHOT_MANIFEST.json`.

**Measured snapshot:** 5,050 unique ULB master records; 35,416 ULB-to-land-region coverage rows; 5,098 distinct ULB codes in coverage; 5,136 distinct ULB/district pairs. The master/coverage names and State labels have zero mismatches among matching codes. The source reports are not interchangeable: the master gives ULB identity/type; the coverage report gives the district/subdistrict/village associations. A ULB may be associated with multiple districts through its covered land regions.

**Current-LGD reconciliation:** Against the directly fetched official 770-district hierarchy, 12 district codes appearing in 92 archived coverage rows are not present in the current official district list. These remain `NOT_IN_CURRENT_OFFICIAL_LGD_SNAPSHOT_REVIEW_REQUIRED`; no replacement codes are inferred. A further 29 current official districts have no ULB coverage row in this snapshot. This is a missing association in the archived report, not proof that the district has no urban local body. A further 60 coverage ULB codes are absent from the ULB master snapshot, and 12 master ULB codes have no coverage rows. These exceptions are fully enumerated in `data/LGD_ULB_RECONCILIATION_AUDIT_08Dec2026.json`. No district-name or State mismatch was found for the rows whose district codes do match the current official hierarchy.

**Verification:** `scripts/build_lgd_ulb_reference.py` deterministically builds the deduplicated 5,136-pair crosswalk; `scripts/import_lgd_ulb_reference_data.py` verifies pinned source archive checksums and regenerates the compressed source tables; `scripts/validate_lgd_ulb_reference.py --strict` validates counts, unique codes/pairs, current official district status and source/output hashes. Focused tests cover unresolved district retention and duplicate master-code rejection.

**Still open:** The archive is source-derived and not a direct OGD export. Current official ULB export/API acquisition, legal/source terms review for public redistribution, reconciliation of all 12 district codes/92 rows, 29 current districts without a coverage row, 60 coverage-only ULB codes and 12 master-only ULB codes, and cross-check against GeoNames remain open. No third-party row is represented as an active BI-BUGS service area. This closes the reproducible archive-import and reconciliation-inventory subtask only, not the complete official municipal-city cross-check or owner approval.

## 10. Unmatched GeoNames-to-LGD district crosswalk audit — 2026-12-25

A reproducible read-only audit utility now inventories every GeoNames populated-place row whose `lgd_district_code` is blank. It creates `data/LOCATION_CROSSWALK_GAP_AUDIT.csv`, grouped by GeoNames State/UT label, GeoNames admin2 code/name and feature-code counts. Each group is explicitly marked `UNRESOLVED_REVIEW_REQUIRED`.

**Snapshot findings:** 119,416 of 549,031 place records have no LGD district crosswalk; 119,380 have a State/UT crosswalk only and 36 lack both State/UT and district crosswalks. The unmatched rows group into 265 distinct GeoNames admin2 combinations. These are review groups, not 265 confirmed missing districts: GeoNames admin2 labels/codes are not LGD district identifiers and may represent divisions, legacy names, renamed districts or other administrative groupings.

**Created:** `scripts/audit_location_crosswalk_gaps.py`, `testing/test_audit_location_crosswalk_gaps.py`, and the generated CSV report. Run `python scripts/audit_location_crosswalk_gaps.py` to regenerate it from the versioned GeoNames snapshot.

**Safety boundary:** The audit does not fuzzy-match, assign, or infer any LGD district code. Do not resolve rows automatically from similar names. Any future mapping requires a source-backed, reviewed crosswalk and explicit evidence. The 119,416 rows remain unresolved; the official LGD ULB export/city cross-check and owner approval also remain open.

## 11. LGD ULB import and district-coverage reconciliation — 2026-12-25

Milestone 80 completes a reproducible import of the latest available 2026-12-08 ULB master and statewise coverage CSV archives, with SHA-256 verification and a deterministic ULB/district crosswalk. The current official State/UT and district hierarchy was refreshed directly from LGD on 2026-12-25.

**Snapshot metrics:** 5,050 unique ULB master records; 35,416 coverage rows; 5,098 ULB codes in coverage; 5,136 unique ULB/district pairs across 753 district codes. Current official LGD reconciliation: 12 district codes/92 coverage rows unresolved; 29 current districts without a coverage row; 60 coverage-only ULB codes; 12 master-only ULB codes; zero master/coverage name or State mismatches; zero district-name/State mismatches among codes present in the current official hierarchy.

**Created:** `scripts/import_lgd_ulb_reference_data.py`, `scripts/build_lgd_ulb_reference.py`, `scripts/validate_lgd_ulb_reference.py`, `testing/test_build_lgd_ulb_reference.py`, and the four versioned data/audit files listed in `data/README.md`.

**Boundary:** The ULB source reports are a third-party archive of LGD source reports, not a direct OGD download. Unresolved district/ULB records are retained with explicit statuses; no code is inferred or discarded. The crosswalk describes administrative land-region coverage, not BI-BUGS service coverage, and does not itself authorize public display.


## 12. GeoNames-to-LGD exact-match candidate review — 2026-12-26 (M-082)

A reproducible candidate generator compares each of the 265 unmatched GeoNames admin2 groups with the current direct-LGD district catalogue. It normalizes Unicode accents, punctuation and generic `District` labels, then requires an exact normalized State/UT name and exact normalized district name. It does not use fuzzy similarity, geographic proximity, alternate-state aliases or inferred administrative relationships.

**Measured candidate inventory:** 48 groups have one exact normalized name-and-State/UT match; 217 groups have no exact match under this deliberately strict rule; zero groups are ambiguous in the current snapshot. The 48 results are **candidates only**, not accepted mappings. The report stores the proposed LGD district code in a field explicitly named `candidate_lgd_district_code`; no `lgd_district_code` is assigned to the source GeoNames records. All 119,416 place records remain unresolved pending independent source-backed review.

**Created:** `scripts/suggest_geonames_lgd_crosswalk_candidates.py`, `testing/test_suggest_geonames_lgd_crosswalk_candidates.py`, and `data/LOCATION_CROSSWALK_CANDIDATES.csv`. Run `python scripts/suggest_geonames_lgd_crosswalk_candidates.py` to regenerate the 265-row candidate inventory. Four focused tests cover accent/prefix normalization, unique exact matches, state mismatch rejection, and ambiguous matches.

**Acceptance boundary:** This reduces manual review effort but does not close the district-parent crosswalk gate, prove municipal boundaries, authorize service coverage, or replace official LGD ULB acquisition. A candidate must be independently checked against an authoritative administrative source before any canonical location data is changed.


## 13. Official OGD LGD Local Bodies API acquisition — 2026-12-26 (M-083)

The official OGD resource page for **Local Government Directory (LGD) - Local Bodies** exposes resource UUID 1a6c26ed-d67c-40ea-aa20-d38d35f341a5 and API endpoint https://api.data.gov.in/resource/1a6c26ed-d67c-40ea-aa20-d38d35f341a5. Its API metadata was retrieved on 2026-12-26 and reported source update timestamp 2026-12-25T06:05:37Z, 353,197 total records, and 15 fields. The first 10,000-row page was retrieved and parsed successfully. The fields include State and local-body codes/names, localBodyTypeName, coverage entity code/name/type and coverage type.

**Critical interpretation:** 353,197 is the total row count of the combined local-government/coverage resource, not the count of urban local bodies. The first page contains District Panchayat, Village Panchayat, Intermediate Panchayat and urban types; all types must be counted and filtered independently. The OGD API page's updated_date is the resource metadata timestamp, not proof that every underlying entity was individually updated on that date.

**Bulk acquisition attempt:** The API's page-embedded key allowed the first 10,000 rows, but later paginated requests timed out or returned HTTP 502, and the limit=all export also returned HTTP 502. No incomplete output is retained. A reproducible importer and five focused tests have been added. It requires a registered data.gov.in API key via DATA_GOV_IN_API_KEY; the key is never committed, printed or written into the manifest. The importer uses 10,000-row pages, retries transient failures, checks stable total/update metadata, writes to a temporary file and atomically publishes the snapshot only after all rows are received.

**Licence review:** The OGD resource page links the Government Open Data License-India. That licence permits lawful commercial and non-commercial use of shareable data subject to attribution, non-endorsement, no-warranty/continuity terms and exclusions (including personal/sensitive data, unauthorized material, provider logos, crests and official symbols). A dataset-level licence field must be confirmed before BI-BUGS publicly redistributes the derived dataset. Suggested attribution and limitations are recorded in data/README.md; no government endorsement is implied.

**Created:** scripts/import_official_ogd_lgd_local_bodies.py and testing/test_import_official_ogd_lgd_local_bodies.py. The official resource metadata and acquisition status are recorded in data/LOCATION_DATA_SOURCE_MANIFEST.json.

**Still open:** Complete API pagination using a registered key; verify all 353,197 records; derive the exact urban-only unique ULB master and coverage associations; reconcile it against the 2026-12-08 third-party snapshot; and resolve the existing exception set. No new official full-data snapshot has been committed and no service coverage is inferred.

## 14. Official OGD full import and urban ULB reconciliation — 2026-12-26 (M-084)

The complete official OGD LGD Local Bodies API snapshot was retrieved successfully: 353,197/353,197 rows over 36 pages; source updated_date `2026-12-26T06:03:00Z`; output SHA-256 `154de4394f540b96103cc9a7665f3a89bf59c99b823fefc7abc248e0626cec27`. The API key was supplied from the local environment and was not stored or printed.

The reproducible urban extractor uses the explicit type allowlist Town Panchayat, Municipality, Municipal Corporations, Notified Area Council, Town Municipal Council, City Municipal Council and NCT Municipal Council. It produced 11,083 urban coverage rows and 5,048 unique local-body codes. The seven type labels have 61, 285, 2,042, 1, 145, 126 and 2,462 unique codes respectively; these counts overlap where a code has multiple source type labels and must not be summed as a total.

**Review exceptions:** 74 codes have multiple type labels; 29 have multiple English-name variants; zero have multiple State assignments. The master output preserves all variants and flags affected codes `REVIEW_REQUIRED`. Against the 2026-12-08 third-party archive: 4,978 codes overlap, 72 archive-only, 70 OGD-only and 31 matched codes have English-name differences. These are source-snapshot differences, not assumed additions/deletions.

**Outputs:** `data/LGD_OGD_LOCAL_BODIES_API.csv.gz`, its manifest, `data/LGD_OGD_URBAN_LOCAL_BODIES_2026-12-26.csv.gz`, `data/LGD_OGD_URBAN_LOCAL_BODY_COVERAGE_2026-12-26.csv.gz`, and `data/LGD_OGD_URBAN_ULB_RECONCILIATION_2026-12-26.json`. Builder: `scripts/build_official_ogd_ulb_reference.py`; focused tests: `testing/test_build_official_ogd_ulb_reference.py`.

**Boundary:** Coverage `entityCode` and `entityType` are retained as source fields; no district ID, city boundary or BI-BUGS service area is inferred. The source archive comparison remains a review queue. The source-specific licence metadata still requires confirmation before production redistribution.

## 15. OGD district-entity crosswalk and GeoNames fuzzy review — 2026-12-26 (M-085)

The 11,083-row urban ULB coverage extract contains 3,151 rows whose `entityType` is `District`, representing 679 unique nonblank entity codes. Compared directly by code with the current 770-district LGD hierarchy: 662 codes exist in LGD; 643 have normalized State/name agreement, while 19 same-code records have source/canonical State or name variants. Seventeen codes are absent from the current LGD snapshot. Eight codes have multiple source descriptors. No code substitution was made, and no absent code was mapped by name. Audit: `data/LGD_OGD_DISTRICT_CROSSWALK_AUDIT_2026-12-26.json`; tool: `scripts/audit_official_ogd_district_crosswalk.py`.

The GeoNames unmatched admin2 inventory contains 265 groups. Existing exact normalized State+name candidates remain 48 (suggestions only). A new fuzzy triage adds 31 high-similarity and 41 possible-similarity candidates for human review; 145 groups have weak/no reliable fuzzy candidate. The CSV stores top/runner-up scores and gaps; no LGD IDs are assigned and no GeoNames source rows are modified. Tool: `scripts/suggest_geonames_lgd_fuzzy_review.py`; output: `data/LOCATION_CROSSWALK_FUZZY_REVIEW.csv`.

These two audits improve review prioritization only. They do not resolve district identities, establish municipal boundaries, prove current official coverage, or activate BI-BUGS service coverage. Owner/authoritative source review remains required for every proposed match and variant.


## 14. Consolidated source exception register — 2026-12-26 (M-088)

The full official OGD snapshot and urban-only extraction are already imported (M-084); the older M-083 acquisition blocker above is historical and superseded. M-088 consolidates the current unresolved exceptions into `data/LGD_GEOLOCATION_EXCEPTION_REVIEW_REGISTER_2026-12-26.csv` with 577 rows across eight categories: 74 ULB type variants, 29 ULB name variants, 72 archive-only codes, 70 OGD-only codes, 31 matched-code name differences, 17 OGD District codes absent from current LGD, 19 same-code district name/State variants, and 265 GeoNames admin2 groups. Every row has a required-evidence description and remains review-only; zero code/name assignments are made. The official OGD manifest and source manifest now record the completed 353,197-row acquisition and 2026-12-26T06:03:00Z update timestamp.

**Still unresolved by evidence, not by tooling:** authoritative disposition of these 577 records; resource-specific redistribution permission/terms; 119,416 GeoNames place records lacking an LGD district code; per-service operating coverage; and owner acceptance. The review register is a complete inventory of the known exception population, not a claim that the exceptions themselves are resolved.

## 15. Dataset-specific licence and redistribution review — 2026-12-26 (M-089)

This is a source-terms evidence review, not legal advice or permission to publish every imported file.

| Source | Evidence found | Current reuse decision |
|---|---|---|
| Official OGD LGD Local Bodies resource | OGD platform publishes the Government Open Data License-India (GODL-India) and its general license permits lawful use/adaptation/publication of shareable, non-sensitive government data subject to attribution, non-endorsement, continuity/no-warranty and exclusions. OGD Terms of Use state that the license metadata element on each individual resource governs unless otherwise noted. | CONDITIONAL. The imported API field list has no resource-specific licence field and the dynamically rendered resource record did not expose its complete metadata during this review. Capture the resource-level license metadata or obtain publisher confirmation before production redistribution. |
| Direct LGD State/UT/district portal data | LGD portal terms disclaim legal status/warranty and direct users to verify with State departments/source authorities; no separately verified blanket redistribution licence for the exact downloaded hierarchy snapshot was captured in this repository. | REFERENCE/INTERNAL REVIEW ONLY until the applicable portal/source permission is confirmed for public redistribution. |
| 2026-12-08 third-party ULB source-report archive | Archive is a third-party copy of LGD source reports. The archive bundle's own redistribution rights/terms were not independently established. | DO NOT REDISTRIBUTE the archived files publicly unless archive rights/permission are confirmed. Keep separate from direct official OGD source. |
| GeoNames India populated-place extract | Source documentation identifies CC BY 4.0. | Reuse subject to CC BY 4.0 attribution and its terms; retain source/version/date and attribution notice. |
| UN M49 country/area list | UN source and statistical purpose are identified; a specific reuse licence decision is not recorded in this project evidence. | Keep source attribution and do not claim a licence conclusion until applicable UN terms are checked. |

### Required public-use controls

1. Treat the resource-level licence metadata as authoritative for each OGD resource; do not infer that the OGD platform footer alone resolves every resource-specific rights question.
2. If GODL-India applies to the resource, publish the provider, resource title, source URL/URI, retrieval/version date and licence attribution statement.
3. Do not imply government endorsement. Preserve the no-warranty and continuity limitations.
4. Exclude personal information, sensitive information and third-party material not covered by the licence; do not reuse government logos, crests or official symbols under GODL-India.
5. Do not publicly redistribute the third-party archive snapshot or direct LGD hierarchy export until their own source terms are confirmed.
6. Keep internal reference use separate from public redistribution; no external publication is approved by this specification.
7. Recheck the exact licence metadata at release time and retain a dated evidence copy.

### Evidence references

- OGD GODL-India: https://www.data.gov.in/Godl
- OGD Terms of Use (resource-level licence metadata governs): https://www.data.gov.in/terms-of-use
- Official LGD Local Bodies resource: https://www.data.gov.in/resource/local-government-directory-lgd-local-bodies
- LGD portal terms: https://lgdirectory.gov.in/termsconditions.do
- MeitY Gazette GODL-India notification: https://www.meity.gov.in/static/uploads/2024/02/Gazette-Notification_OpenDataLicense_13.02.2017.pdf
- GeoNames download/terms: https://www.geonames.org/export/

**Disposition:** Source-level licence discovery is documented. Public redistribution approval remains BLOCKED for the OGD resource until resource-specific metadata/confirmation is captured, for direct LGD hierarchy until source permission is confirmed, and for third-party archive until archive terms are confirmed. This does not block continued internal documentation and validation. It does block public dataset hosting/redistribution and public production selector publication from those restricted/uncleared sources.


## 16. Official OGD hierarchy-level coverage audit — 2026-12-28 (M-122)

A reproducible read-only audit was run against the complete pinned official OGD LGD Local Bodies API snapshot (353,197 rows; source update timestamp 2026-12-26T06:03:00Z; SHA-256 verified against its manifest). The audit is recorded in data/LGD_ADMIN_HIERARCHY_COVERAGE_AUDIT_2026-12-28.json and can be regenerated with:

```bash
python scripts/audit_lgd_hierarchy_coverage.py
```

**Observed source entityType counts:**

| Source entity type | Rows | Interpretation |
|---|---:|---|
| District | 3,868 | Repeated district coverage rows; not a one-row-per-district master |
| Subistrict | 13,429 | Source's literal spelling; candidate tehsil/subdistrict coverage rows, not a verified complete master |
| Village | 335,900 | Village-level coverage rows; must not be relabelled as Ward |
| Ward | 0 | No Ward entity type exists in this snapshot |

The dataset includes 304,348 Full and 48,849 Partial coverage rows. Source date_updated values span 2024-07-16 through 2026-04-21; the resource metadata update timestamp is not an assertion that every row was updated then.

**Madhya Pradesh subset:** 384 District rows, 727 Subistrict rows and 28,920 Village rows. This demonstrates that the source contains subdistrict coverage records for Madhya Pradesh, but does not establish complete Tehsil coverage for the State or a complete Ward register for any district.

**Integrity and limits:** The source snapshot has 17,252 repeated (stateCode, entityType, entityCode) keys and 49 keys with multiple entity names; these reflect repeated/variant coverage associations and must not be treated as unique canonical entities without source-specific review. The audit records 577 exception-register rows, all still UNRESOLVED_REVIEW_ONLY. No missing Ward IDs, Tehsil IDs, parent relationships, names or district mappings are inferred. Source records remain unchanged.

**Conclusion:** The official OGD resource is a mixed local-body and coverage dataset, not a complete canonical State → District → Tehsil → Ward hierarchy. It supplies useful District/Subistrict/Village coverage evidence, but does not supply Ward records. At M-122, a separate authoritative Ward source and a validated Tehsil master/crosswalk were still required. M-125 later acquired and validated the dedicated official OGD Sub-District master (see Section 17); the Ward source remains a separate acquisition gate. Until Ward data is acquired and validated, a public selector must not pretend the four levels are complete; the eventual product needs a clear manual fallback and source-backed availability state.

**Acceptance boundary:** M-122 closes the reproducible source entity-level feasibility audit only. It does not close the 577 exception dispositions, establish complete Tehsil/Ward coverage, resolve redistribution terms for every source, approve a map provider, implement the selector, or assert BI-BUGS service availability.

## 17. Dedicated official OGD District and Sub-District source import — M-125 (2026-12-28)

The dedicated official OGD resources were queried using the existing DATA_GOV_IN_API_KEY from the protected user config; the key was never printed or stored in the repository. Full snapshots and manifests are pinned:

| Resource | Resource UUID | API metadata updated | Imported rows | Snapshot SHA-256 |
|---|---|---|---:|---|
| LGD Districts | 37231365-78ba-44d5-ac22-3deec40b9197 | 2026-12-28T03:00:23Z | 785 | bbbde508d660a15a17cc2387fa8d0d956856555c02d595c5b464ba52698666f6 |
| LGD Sub-Districts | 6be51a29-876a-403a-a6da-42fde795e751 | 2026-12-28T03:30:28Z | 7,151 | e1b5565179c1c5fe92bd9a0cffbabc15bf50b84ed3c41da9b90864ae7329e11e |

**Verified hierarchy:** both resources contain 36 States/UTs; 785 unique state/district codes; 7,151 unique state/subdistrict codes; 783 distinct state/district parent pairs referenced by Sub-District rows. All 7,151 Sub-District rows resolve to a District code in the paired master and the State code matches. There are zero orphan parent rows, zero parent-state mismatches, zero duplicate district/subdistrict code keys and zero English-name conflicts. Two District records have no Sub-District rows; retain that fact rather than inventing children.

**Owner-selected state reference counts:** Madhya Pradesh 55 District / 435 Sub-District; Rajasthan 50 / 426; Uttar Pradesh 75 / 350. These are administrative reference counts only, not BI-BUGS service coverage.

**Data quality caveats:** 37 District rows have no local-language district label; 3,860 Sub-District rows have no local-language subdistrict label; one Sub-District row has no Census 2011 code. Preserve blanks; do not fabricate Hindi labels or census codes. Most importantly, the Sub-District resource metadata reports updated_date 2026-12-28T03:30:28Z, but all 7,151 row-level last_updated values are 2024-10-07. Metadata refresh must not be represented as row-level freshness or proof of current ground truth. Recheck the live LGD/NAPIX source and state-level changes before public use.

**Reproducibility:** regenerate with python scripts/import_official_ogd_lgd_districts.py and python scripts/import_official_ogd_lgd_subdistricts.py (DATA_GOV_IN_API_KEY must be provided in the environment), then run python scripts/validate_official_ogd_lgd_admin_hierarchy.py. The audit is data/LGD_ADMIN_DISTRICT_SUBDISTRICT_AUDIT_2026-12-28.json. Import scripts never print or persist the key.

### 17.1 Ward-source discovery — current acquisition boundary

The official LGD portal exposes a dedicated “LGD Codes of Wards” report at https://lgdirectory.gov.in/viewWard.do. The page requires State, Hierarchy Level, Local Body Type and a CAPTCHA before returning data. Do not bypass the CAPTCHA or scrape around it.

The NIC NAPIX platform is the official authorized-developer API exchange for government APIs. An OpenForge LGD/NAPIX integration reference documents a Ward endpoint pattern /wards/v1/page/{}, API base https://delhigw.napix.gov.in/nic/lgd/, and client credentials API_CLIENT_ID/API_CLIENT_SECRET. This is an implementation reference, not a verified publisher API contract or evidence that BI-BUGS is authorized. NAPIX client credentials are not configured in the project environment. No Ward API call, Ward data import or Ward count has been verified.

**Next Ward gate:** obtain authorized NAPIX access or an official downloadable Ward export through an approved route; verify publisher documentation, schema, pagination, parent local-body IDs, versioning, update timestamps, coverage and redistribution terms; then acquire a pinned snapshot and reconcile it against the LGD Ward report. Until this gate passes, the requested Ward selector remains incomplete. The 3,820,958 baseline shown in the OpenForge integration README is third-party implementation metadata and must not be treated as an official verified count.

**M-125 boundary:** the District → Sub-District/Tehsil reference chain is now independently acquired and parent-validated. Ward data remains unacquired; Sub-District row-level freshness and missing local-language labels remain review issues. No public selector, geolocation, map provider or BI-BUGS service coverage is approved.

**Source references:** https://www.data.gov.in/resource/local-government-directory-lgd-districts ; https://www.data.gov.in/resource/local-government-directory-lgd-sub-districts ; https://lgdirectory.gov.in/viewWard.do ; https://www.nic.gov.in/service/napix/ ; https://openforge.gov.in/plugins/git/lgd-db-sync-using-napix-api/sync-lgd-python?a=blame&f=README.md&hb=35dd6057b468ca2caf16200fa37b699948a6f23c


## 18. M-134 — GeoNames crosswalk review refreshed against dedicated official OGD Districts (2026-12-28)

The earlier exact/fuzzy GeoNames candidate reports used the direct LGD portal hierarchy snapshot containing 770 districts. M-125 separately imported the dedicated OGD District resource, containing 785 unique district codes across 36 States/UTs, with source metadata updated `2026-12-28T03:00:23Z` and SHA-256 `bbbde508d660a15a17cc2387fa8d0d956856555c02d595c5b464ba52698666f6`. M-134 refreshes the candidate evidence against this newer, separately versioned OGD reference without overwriting historical reports.

**Reproducible builder:** `scripts/build_official_ogd_district_crosswalk_review.py`. It verifies the compressed source snapshot against its manifest checksum, rejects blank required identifiers, duplicate district codes/state-district pairs, unexpected row counts and State/UT coverage other than 36, then generates:

- `data/LGD_OGD_DISTRICTS_CROSSWALK_REFERENCE_2026-12-28.json` — normalized review reference derived from the 785-row OGD District snapshot.
- `data/LOCATION_CROSSWALK_CANDIDATES_OGD_2026-12-28.csv` — 265 GeoNames admin2 groups compared using exact normalized State/UT and district name.
- `data/LOCATION_CROSSWALK_FUZZY_REVIEW_OGD_2026-12-28.csv` — review-only similarity triage with best candidate and runner-up.

**Updated results:** 78 unique exact normalized State/name candidates; 187 groups with no exact candidate; zero ambiguous exact candidates. Fuzzy triage classifies 30 additional high-similarity groups, 35 possible-similarity groups and 122 weak/no-match groups; the 78 exact candidates are counted separately. The prior 770-district reports remain preserved as historical snapshots.

**No assignment / no false closure:** All 78 exact candidates and 65 fuzzy candidates remain review-only. No candidate is promoted to a canonical mapping. The GeoNames source remains unchanged: 549,031 total place records, 119,416 with blank LGD district code. The 577-row consolidated location exception register remains `UNRESOLVED_REVIEW_ONLY`; M-134 improves evidence freshness for its 265 GeoNames groups but does not resolve the source-identity exceptions, Ward acquisition, licensing, BI-BUGS service coverage or public selector authorization.

**Focused verification:** `testing/test_m134_official_ogd_crosswalk_review.py` checks source checksum/version, 785 unique districts/36 States, complete 265-group coverage, exact/fuzzy counts, review-only statuses, unchanged 119,416 unassigned GeoNames rows and preservation of the historical candidate files.

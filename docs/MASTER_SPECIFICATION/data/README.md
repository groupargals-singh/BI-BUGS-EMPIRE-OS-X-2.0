# BI-BUGS Location Reference Data

**Catalogue:** `BBE-LOCATION-REFERENCE-DATA-001`  
**Snapshots:** direct LGD States/UTs and districts refreshed 2026-12-25; LGD ULB/coverage source reports dated 2026-12-08; UN M49 and GeoNames snapshots retained from 2026-11-22. UTC timestamps and SHA-256 checksums are in the manifests.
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
| `LOCATION_CROSSWALK_CANDIDATES.csv` | Strict exact normalized State/UT + district-name candidate suggestions; suggestions are not assigned mappings | 48 unique candidates; 217 groups without exact candidates; zero ambiguous groups |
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

The Ministry of Panchayati Raj resource [LGD - Local Bodies](https://www.data.gov.in/resource/local-government-directory-lgd-local-bodies) exposes resource UUID 1a6c26ed-d67c-40ea-aa20-d38d35f341a5 through the OGD API. API metadata retrieved on 2026-12-26 reports source update timestamp 2026-12-25T06:05:37Z, 353,197 total records, and 15 fields including localBodyCode, localBodyTypeName, entityCode, entityType and coverageType. The first 10,000-row page was retrieved successfully. This is a mixed local-government dataset, not a 353,197-row urban-local-body list; rural and urban local-body types must be separated before comparison.

A full paginated export was attempted with the API key exposed by the resource page, but subsequent requests timed out or returned HTTP 502. The key is not stored in this repository. The reproducible importer is scripts/import_official_ogd_lgd_local_bodies.py; it requires a registered API key in DATA_GOV_IN_API_KEY, writes only a complete gzip CSV plus manifest, reports page progress, and discards partial downloads. Obtain an API key through a registered data.gov.in account (see [OGD Help](https://data.gov.in/help)); never commit it or place it in frontend code.

### OGD licence and attribution boundary

The Government Open Data License-India permits lawful commercial and non-commercial use, adaptation and publication of shareable OGD data, subject to its conditions. At minimum, publish the data provider, source URL/URI and licence; do not imply government endorsement; respect the no-warranty and continuity clauses; and do not reuse excluded personal/sensitive data, unauthorized material, provider logos, crests or official symbols under this licence. The resource page links to the licence, but resource-specific licence metadata must still be checked before a production redistribution decision.

Suggested attribution: Ministry of Panchayati Raj, Government of India, Local Government Directory (LGD) - Local Bodies, Open Government Data Platform India, resource UUID 1a6c26ed-d67c-40ea-aa20-d38d35f341a5, retrieved [date], published under Government Open Data License-India: https://www.meity.gov.in/static/uploads/2024/02/Gazette-Notification_OpenDataLicense_13.02.2017.pdf.

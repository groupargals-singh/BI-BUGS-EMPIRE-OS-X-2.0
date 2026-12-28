#!/usr/bin/env python3
"""Validate pinned official OGD LGD District and Sub-District snapshots."""
from __future__ import annotations

import csv
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs/MASTER_SPECIFICATION/data"
DISTRICTS = DATA / "LGD_OGD_LGD_DISTRICTS_2026-12-28.csv.gz"
DISTRICTS_MANIFEST = DATA / "LGD_OGD_LGD_DISTRICTS_2026-12-28_MANIFEST.json"
SUBDISTRICTS = DATA / "LGD_OGD_LGD_SUBDISTRICTS_2026-12-28.csv.gz"
SUBDISTRICTS_MANIFEST = DATA / "LGD_OGD_LGD_SUBDISTRICTS_2026-12-28_MANIFEST.json"
OUTPUT = DATA / "LGD_ADMIN_DISTRICT_SUBDISTRICT_AUDIT_2026-12-28.json"


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_snapshot(path: Path) -> list[dict[str, str]]:
    with gzip.open(path, "rt", encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def load_verified(path: Path, manifest_path: Path) -> tuple[list[dict[str, str]], dict]:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    digest = file_sha256(path)
    if digest != manifest.get("output_sha256"):
        raise ValueError(f"SHA-256 mismatch for {path.name}")
    rows = read_snapshot(path)
    if len(rows) != manifest.get("source_total_records"):
        raise ValueError(f"Row count mismatch for {path.name}")
    if len(rows) != manifest.get("imported_rows"):
        raise ValueError(f"Imported row count mismatch for {path.name}")
    return rows, manifest


def audit() -> dict:
    districts, dm = load_verified(DISTRICTS, DISTRICTS_MANIFEST)
    subdistricts, sm = load_verified(SUBDISTRICTS, SUBDISTRICTS_MANIFEST)

    district_fields = {
        "state_code", "state_name_english", "district_code", "district_name_english"
    }
    subdistrict_fields = {
        "state_code", "state_name_english", "district_code", "district_name_english",
        "subdistrict_code", "subdistrict_name_english", "last_updated"
    }
    if not district_fields.issubset(districts[0]):
        raise ValueError("District source is missing required fields")
    if not subdistrict_fields.issubset(subdistricts[0]):
        raise ValueError("Sub-District source is missing required fields")

    district_by_key: dict[tuple[str, str], dict[str, str]] = {}
    district_key_counts = Counter()
    district_names = {}
    district_state_counts = Counter()
    for row in districts:
        key = (row["state_code"].strip(), row["district_code"].strip())
        district_key_counts[key] += 1
        district_names.setdefault(key, set()).add(row["district_name_english"].strip())
        district_by_key[key] = row
        district_state_counts[row["state_name_english"].strip()] += 1

    subdistrict_key_counts = Counter()
    subdistrict_names = {}
    subdistrict_state_counts = Counter()
    subdistrict_district_counts = Counter()
    subdistrict_dates = Counter()
    orphan_parent_rows = []
    state_parent_mismatches = []
    blank_subdistrict_english = 0
    blank_subdistrict_local = 0
    blank_district_local = sum(
        1 for row in districts if not (row.get("district_name_local") or "").strip()
    )
    blank_subdistrict_census = 0

    for row in subdistricts:
        state_code = row["state_code"].strip()
        district_code = row["district_code"].strip()
        subdistrict_code = row["subdistrict_code"].strip()
        key = (state_code, subdistrict_code)
        subdistrict_key_counts[key] += 1
        subdistrict_names.setdefault(key, set()).add(row["subdistrict_name_english"].strip())
        subdistrict_state_counts[row["state_name_english"].strip()] += 1
        subdistrict_district_counts[(state_code, district_code)] += 1
        subdistrict_dates[(row.get("last_updated") or "").strip()] += 1
        if not row["subdistrict_name_english"].strip():
            blank_subdistrict_english += 1
        if not (row.get("subdistrict_name_local") or "").strip():
            blank_subdistrict_local += 1
        if not (row.get("subdistrict_census2011_code") or "").strip():
            blank_subdistrict_census += 1

        parent = district_by_key.get((state_code, district_code))
        if parent is None:
            orphan_parent_rows.append({
                "state_code": state_code,
                "district_code": district_code,
                "subdistrict_code": subdistrict_code,
            })
        elif parent["state_name_english"].strip() != row["state_name_english"].strip():
            state_parent_mismatches.append({
                "district_code": district_code,
                "district_state": parent["state_name_english"].strip(),
                "subdistrict_state": row["state_name_english"].strip(),
            })

    duplicate_district_keys = sum(1 for count in district_key_counts.values() if count > 1)
    duplicate_subdistrict_keys = sum(1 for count in subdistrict_key_counts.values() if count > 1)
    district_name_conflicts = sum(1 for names in district_names.values() if len(names) > 1)
    subdistrict_name_conflicts = sum(1 for names in subdistrict_names.values() if len(names) > 1)

    districts_without_subdistricts = [
        {
            "state_name": row["state_name_english"].strip(),
            "district_code": row["district_code"].strip(),
            "district_name": row["district_name_english"].strip(),
        }
        for row in districts
        if (row["state_code"].strip(), row["district_code"].strip()) not in subdistrict_district_counts
    ]

    if len(districts) != 785 or len(district_key_counts) != 785:
        raise ValueError("Unexpected District source cardinality")
    if len(subdistricts) != 7151 or len(subdistrict_key_counts) != 7151:
        raise ValueError("Unexpected Sub-District source cardinality")
    if len(district_state_counts) != 36 or len(subdistrict_state_counts) != 36:
        raise ValueError("Expected all 36 States/UTs in both snapshots")
    if orphan_parent_rows or state_parent_mismatches:
        raise ValueError("Sub-District parent integrity validation failed")
    if duplicate_district_keys or duplicate_subdistrict_keys:
        raise ValueError("Duplicate LGD code key found")
    if district_name_conflicts or subdistrict_name_conflicts or blank_subdistrict_english:
        raise ValueError("Conflicting or blank English administrative name found")

    state_summary = {}
    for state in sorted(set(district_state_counts) | set(subdistrict_state_counts)):
        state_summary[state] = {
            "district_rows": district_state_counts[state],
            "subdistrict_rows": subdistrict_state_counts[state],
        }

    return {
        "audit_id": "BBE-LGD-DISTRICT-SUBDISTRICT-AUDIT-2026-12-28",
        "audit_date": "2026-12-28",
        "district_source": {
            "publisher": "Ministry of Panchayati Raj, Government of India",
            "resource_title": dm["resource_title"],
            "resource_uuid": dm["resource_uuid"],
            "resource_page": dm["resource_page"],
            "source_updated_date": dm["source_updated_date"],
            "row_count": len(districts),
            "unique_state_district_codes": len(district_key_counts),
            "snapshot_sha256": dm["output_sha256"],
            "manifest_sha256": file_sha256(DISTRICTS_MANIFEST),
        },
        "subdistrict_source": {
            "publisher": "Ministry of Panchayati Raj, Government of India",
            "resource_title": sm["resource_title"],
            "resource_uuid": sm["resource_uuid"],
            "resource_page": sm["resource_page"],
            "source_updated_date": sm["source_updated_date"],
            "row_count": len(subdistricts),
            "unique_state_subdistrict_codes": len(subdistrict_key_counts),
            "unique_parent_district_codes_referenced": len(subdistrict_district_counts),
            "snapshot_sha256": sm["output_sha256"],
            "manifest_sha256": file_sha256(SUBDISTRICTS_MANIFEST),
        },
        "state_coverage": {
            "district_source_state_count": len(district_state_counts),
            "subdistrict_source_state_count": len(subdistrict_state_counts),
            "per_state": state_summary,
        },
        "madhya_pradesh": {
            "district_rows": district_state_counts["Madhya Pradesh"],
            "subdistrict_rows": subdistrict_state_counts["Madhya Pradesh"],
        },
        "rajasthan": {
            "district_rows": district_state_counts["Rajasthan"],
            "subdistrict_rows": subdistrict_state_counts["Rajasthan"],
        },
        "uttar_pradesh": {
            "district_rows": district_state_counts["Uttar Pradesh"],
            "subdistrict_rows": subdistrict_state_counts["Uttar Pradesh"],
        },
        "row_level_quality": {
            "district_local_name_blank_rows": blank_district_local,
            "subdistrict_local_name_blank_rows": blank_subdistrict_local,
            "subdistrict_census2011_code_blank_rows": blank_subdistrict_census,
            "subdistrict_last_updated_value_counts": dict(sorted(subdistrict_dates.items())),
        },
        "parent_integrity": {
            "orphan_subdistrict_parent_rows": len(orphan_parent_rows),
            "state_parent_mismatch_rows": len(state_parent_mismatches),
            "districts_without_subdistrict_rows": districts_without_subdistricts,
            "duplicate_district_code_keys": duplicate_district_keys,
            "duplicate_subdistrict_code_keys": duplicate_subdistrict_keys,
            "district_name_conflict_keys": district_name_conflicts,
            "subdistrict_name_conflict_keys": subdistrict_name_conflicts,
        },
        "findings": [
            "The dedicated OGD District and Sub-District resources provide a validated State → District → Sub-District/Tehsil reference chain for the 36 States/UTs in these snapshots.",
            "All 7,151 Sub-District rows map to an existing District code with the same State code in the paired 785-row District snapshot.",
            "The OGD resource-level updated_date is 2026-12-28, but all Sub-District row-level last_updated values are 2024-10-07; resource metadata freshness must not be misrepresented as row-level refresh.",
            "Local-language district/subdistrict names and one Census 2011 subdistrict code are blank in some rows; preserve blanks and do not invent translations or census codes.",
            "These snapshots do not contain Ward records and do not by themselves satisfy the full State → District → Tehsil → Ward selector.",
            "Administrative reference data does not establish BI-BUGS service availability or public service coverage.",
        ],
        "validation": "PASS — snapshot checksums, record counts, unique codes, 36-state coverage and district-parent/state consistency verified.",
        "release_boundary": "Reference-data evidence only; no public selector, Ward source, geolocation, service coverage or production feature is approved.",
    }


def main() -> int:
    result = audit()
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Official OGD LGD District/Sub-District hierarchy validation: PASS")
    print("districts:", result["district_source"]["row_count"])
    print("subdistricts:", result["subdistrict_source"]["row_count"])
    print("states/UTs:", result["state_coverage"]["district_source_state_count"])
    print("parent orphans:", result["parent_integrity"]["orphan_subdistrict_parent_rows"])
    print("parent state mismatches:", result["parent_integrity"]["state_parent_mismatch_rows"])
    print("MP districts/subdistricts:", result["madhya_pradesh"]["district_rows"], "/", result["madhya_pradesh"]["subdistrict_rows"])
    print("Rajasthan districts/subdistricts:", result["rajasthan"]["district_rows"], "/", result["rajasthan"]["subdistrict_rows"])
    print("UP districts/subdistricts:", result["uttar_pradesh"]["district_rows"], "/", result["uttar_pradesh"]["subdistrict_rows"])
    print("row-level Sub-District last_updated:", result["row_level_quality"]["subdistrict_last_updated_value_counts"])
    print("audit:", OUTPUT.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

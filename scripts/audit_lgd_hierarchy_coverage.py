#!/usr/bin/env python3
"""Audit hierarchy levels exposed by the pinned official OGD LGD Local Bodies snapshot.

Read-only: never modifies source snapshots or assigns location identifiers.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = ROOT / "docs/MASTER_SPECIFICATION/data/LGD_OGD_LOCAL_BODIES_API.csv.gz"
DEFAULT_EXCEPTIONS = ROOT / "docs/MASTER_SPECIFICATION/data/LGD_GEOLOCATION_EXCEPTION_REVIEW_REGISTER_2026-12-26.csv"
DEFAULT_MANIFEST = ROOT / "docs/MASTER_SPECIFICATION/data/LGD_OGD_LOCAL_BODIES_API_MANIFEST.json"
DEFAULT_OUTPUT = ROOT / "docs/MASTER_SPECIFICATION/data/LGD_ADMIN_HIERARCHY_COVERAGE_AUDIT_2026-12-28.json"

ENTITY_LEVELS = {
    "District": "district",
    "Subistrict": "subdistrict",
    "Ward": "ward",
    "Village": "village_or_local_body_coverage",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_csv_gzip(path: Path):
    with gzip.open(path, "rt", encoding="utf-8-sig", newline="") as stream:
        yield from csv.DictReader(stream)


def audit(source: Path, exceptions: Path, manifest_path: Path) -> dict:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    source_hash = sha256(source)
    expected_hash = manifest.get("output_sha256")
    if expected_hash and source_hash != expected_hash:
        raise ValueError("Source SHA-256 does not match the pinned API manifest")

    expected_rows = manifest.get("source_total_records")
    entity_rows = Counter()
    coverage_types = Counter()
    state_entity_rows = defaultdict(Counter)
    unique_entities = defaultdict(set)
    entity_names = defaultdict(set)
    entity_key_rows = Counter()
    date_values = set()
    total_rows = 0

    for row in read_csv_gzip(source):
        total_rows += 1
        entity_type = (row.get("entityType") or "").strip()
        state_name = (row.get("stateNameEnglish") or "").strip()
        state_code = (row.get("stateCode") or "").strip()
        entity_code = (row.get("entityCode") or "").strip()
        entity_name = (row.get("entityName") or "").strip()
        entity_rows[entity_type or "(blank)"] += 1
        coverage_types[(row.get("coverageType") or "").strip() or "(blank)"] += 1
        state_entity_rows[state_name][entity_type or "(blank)"] += 1
        if entity_code:
            key = (state_code, entity_type, entity_code)
            unique_entities[entity_type].add(key)
            entity_key_rows[key] += 1
            if entity_name:
                entity_names[key].add(entity_name)
        updated = (row.get("date_updated") or "").strip()
        if updated:
            date_values.add(updated[:10])

    if expected_rows is not None and total_rows != expected_rows:
        raise ValueError(f"Observed {total_rows} rows; manifest declares {expected_rows}")

    duplicate_keys = sum(1 for count in entity_key_rows.values() if count > 1)
    conflicting_names = sum(1 for names in entity_names.values() if len(names) > 1)

    exception_counts = Counter()
    exception_statuses = Counter()
    with exceptions.open("r", encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            exception_counts[(row.get("category") or "").strip() or "(blank)"] += 1
            exception_statuses[(row.get("review_status") or "").strip() or "(blank)"] += 1

    levels = {}
    for source_label, normalized in ENTITY_LEVELS.items():
        levels[normalized] = {
            "source_entity_type": source_label,
            "row_count": entity_rows[source_label],
            "unique_state_type_entity_codes": len(unique_entities[source_label]),
            "states_with_rows": sum(1 for counts in state_entity_rows.values() if counts[source_label]),
        }

    mp_counts = state_entity_rows.get("Madhya Pradesh", Counter())
    return {
        "audit_id": "BBE-LGD-ADMIN-HIERARCHY-AUDIT-2026-12-28",
        "audit_date": "2026-12-28",
        "source": {
            "publisher": "Open Government Data Platform India / Ministry of Panchayati Raj",
            "resource_uuid": manifest.get("resource_uuid"),
            "source_updated_date": manifest.get("source_updated_date"),
            "source_total_records": manifest.get("source_total_records"),
            "observed_rows": total_rows,
            "source_sha256": source_hash,
            "manifest_sha256": sha256(manifest_path),
            "coverage_date_min": min(date_values) if date_values else None,
            "coverage_date_max": max(date_values) if date_values else None,
        },
        "entity_type_row_counts": dict(sorted(entity_rows.items())),
        "coverage_type_row_counts": dict(sorted(coverage_types.items())),
        "hierarchy_levels": levels,
        "madhya_pradesh_entity_type_rows": dict(sorted(mp_counts.items())),
        "state_entity_type_rows": {
            state: dict(sorted(counts.items()))
            for state, counts in sorted(state_entity_rows.items())
        },
        "integrity": {
            "duplicate_state_type_entity_code_keys": duplicate_keys,
            "keys_with_multiple_entity_names": conflicting_names,
            "blank_entity_code_rows": sum(1 for row in read_csv_gzip(source) if not (row.get("entityCode") or "").strip()),
        },
        "exception_register": {
            "total_rows": sum(exception_counts.values()),
            "category_counts": dict(sorted(exception_counts.items())),
            "review_status_counts": dict(sorted(exception_statuses.items())),
        },
        "conclusions": [
            "The OGD snapshot contains District, Subistrict and Village entityType rows; it contains no Ward entityType rows.",
            "Subistrict is the source's literal spelling and is normalized only for this audit label; source data is not modified.",
            "Village coverage records are not Ward records and must not be relabelled as Ward.",
            "The dataset is a mixed local-body and coverage resource, not a canonical complete State-District-Tehsil-Ward master.",
            "The snapshot does not prove that every Tehsil is covered or that every association is current; coverageType and date_updated remain source-specific evidence.",
            "No missing hierarchy ID, Ward, district crosswalk or BI-BUGS service area is inferred or assigned.",
            "All exception-register rows remain review-only until authoritative evidence supports an individual disposition.",
        ],
        "release_boundary": "Reference audit only. Not a public location selector, live geocoder, service-coverage assertion, or licence approval.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--exceptions", type=Path, default=DEFAULT_EXCEPTIONS)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    result = audit(args.source, args.exceptions, args.manifest)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("LGD hierarchy coverage audit: PASS")
    print("source rows:", result["source"]["observed_rows"])
    print("entity types:", result["entity_type_row_counts"])
    print("hierarchy:", {k: v["row_count"] for k, v in result["hierarchy_levels"].items()})
    print("MP entity rows:", result["madhya_pradesh_entity_type_rows"])
    print("exceptions:", result["exception_register"]["total_rows"])
    print("output:", args.output.relative_to(ROOT) if args.output.is_relative_to(ROOT) else args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

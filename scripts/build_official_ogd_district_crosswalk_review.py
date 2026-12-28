#!/usr/bin/env python3
"""Build versioned GeoNames→current OGD-LGD district review candidates.

The output is a review aid only. It never changes GeoNames source records or
assigns an LGD district code. Exact and fuzzy matches remain unapproved.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs" / "MASTER_SPECIFICATION" / "data"
SOURCE = DATA / "LGD_OGD_LGD_DISTRICTS_2026-12-28.csv.gz"
MANIFEST = DATA / "LGD_OGD_LGD_DISTRICTS_2026-12-28_MANIFEST.json"
GROUPS = DATA / "LOCATION_CROSSWALK_GAP_AUDIT.csv"
REFERENCE = DATA / "LGD_OGD_DISTRICTS_CROSSWALK_REFERENCE_2026-12-28.json"
CANDIDATES = DATA / "LOCATION_CROSSWALK_CANDIDATES_OGD_2026-12-28.csv"
FUZZY = DATA / "LOCATION_CROSSWALK_FUZZY_REVIEW_OGD_2026-12-28.csv"

sys.path.insert(0, str(ROOT))
from scripts.suggest_geonames_lgd_crosswalk_candidates import build_candidates
from scripts.suggest_geonames_lgd_fuzzy_review import build as build_fuzzy


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_districts(source: Path, manifest_path: Path) -> tuple[list[dict], dict]:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    actual_hash = sha256(source)
    if actual_hash != manifest.get("output_sha256"):
        raise ValueError("OGD District snapshot checksum does not match its manifest")
    districts = []
    seen_codes = set()
    seen_state_district = set()
    states = set()
    with gzip.open(source, "rt", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            code = (row.get("district_code") or "").strip()
            name = (row.get("district_name_english") or "").strip()
            state_code = (row.get("state_code") or "").strip()
            state = (row.get("state_name_english") or "").strip()
            if not all((code, name, state_code, state)):
                raise ValueError("Blank required district/state identifier or name in OGD source")
            if code in seen_codes:
                raise ValueError(f"Duplicate OGD district code: {code}")
            pair = (state_code, code)
            if pair in seen_state_district:
                raise ValueError(f"Duplicate OGD state/district pair: {pair}")
            seen_codes.add(code)
            seen_state_district.add(pair)
            states.add(state_code)
            districts.append({
                "lgd_district_code": code,
                "district_name": name,
                "district_name_local": (row.get("district_name_local") or "").strip(),
                "lgd_state_code": state_code,
                "state_name": state,
                "state_name_local": (row.get("state_name_local") or "").strip(),
                "state_or_ut": "",
            })
    expected = manifest.get("imported_rows")
    if len(districts) != expected:
        raise ValueError(f"Imported row count mismatch: {len(districts)} != {expected}")
    if len(states) != 36:
        raise ValueError(f"Expected 36 States/UTs; found {len(states)}")
    return districts, {
        "source_sha256": actual_hash,
        "source_updated_date": manifest.get("source_updated_date"),
        "district_rows": len(districts),
        "unique_district_codes": len(seen_codes),
        "state_count": len(states),
    }


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def build(source: Path = SOURCE, manifest_path: Path = MANIFEST,
          groups_path: Path = GROUPS, reference_path: Path = REFERENCE,
          candidates_path: Path = CANDIDATES, fuzzy_path: Path = FUZZY) -> dict:
    districts, source_metrics = load_districts(source, manifest_path)
    with groups_path.open(encoding="utf-8", newline="") as handle:
        groups = list(csv.DictReader(handle))
    candidate_rows, candidate_metrics = build_candidates(groups, districts)
    fuzzy_rows, fuzzy_metrics = build_fuzzy(groups, districts, candidate_rows)

    reference = {
        "reference_id": "BBE-OGD-LGD-DISTRICT-CROSSWALK-2026-12-28",
        "source_manifest": str(manifest_path.relative_to(ROOT)),
        "source_snapshot": str(source.relative_to(ROOT)),
        **source_metrics,
        "mapping_policy": "REVIEW_ONLY_NO_SOURCE_ASSIGNMENT",
        "districts": districts,
    }
    reference_path.write_text(json.dumps(reference, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_csv(candidates_path, candidate_rows, [
        "admin1_name", "admin2_code", "admin2_name", "record_count",
        "normalized_state", "normalized_admin2", "candidate_lgd_district_code",
        "candidate_district_name", "candidate_state_name", "candidate_status",
    ])
    write_csv(fuzzy_path, fuzzy_rows, [
        "admin1_name", "admin2_code", "admin2_name", "record_count",
        "candidate_lgd_district_code", "candidate_district_name", "candidate_state_name",
        "similarity_score", "runner_up_district_name", "runner_up_score", "score_gap",
        "review_priority", "review_status",
    ])
    return {
        "source": source_metrics,
        "candidate_review": candidate_metrics,
        "fuzzy_review": fuzzy_metrics,
        "outputs": [str(reference_path.relative_to(ROOT)),
                    str(candidates_path.relative_to(ROOT)), str(fuzzy_path.relative_to(ROOT))],
        "assignment_policy": "NO_LGD_CODES_ASSIGNED_TO_GEONAMES_SOURCE_ROWS",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--manifest", type=Path, default=MANIFEST)
    parser.add_argument("--groups", type=Path, default=GROUPS)
    parser.add_argument("--reference-output", type=Path, default=REFERENCE)
    parser.add_argument("--candidates-output", type=Path, default=CANDIDATES)
    parser.add_argument("--fuzzy-output", type=Path, default=FUZZY)
    args = parser.parse_args()
    metrics = build(args.source, args.manifest, args.groups, args.reference_output,
                    args.candidates_output, args.fuzzy_output)
    print("Official OGD district crosswalk review: PASS — source checksum, unique codes and 36-State coverage verified")
    print(json.dumps(metrics, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

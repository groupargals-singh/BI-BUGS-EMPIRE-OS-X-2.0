#!/usr/bin/env python3
"""Suggest exact-name/state GeoNames-to-LGD district candidates without assigning IDs."""
from __future__ import annotations

import argparse
import csv
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs" / "MASTER_SPECIFICATION" / "data"
DEFAULT_GROUPS = DATA / "LOCATION_CROSSWALK_GAP_AUDIT.csv"
DEFAULT_LGD = DATA / "INDIA_LGD_STATES_DISTRICTS.json"
DEFAULT_OUTPUT = DATA / "LOCATION_CROSSWALK_CANDIDATES.csv"
FIELDS = [
    "admin1_name", "admin2_code", "admin2_name", "record_count",
    "normalized_state", "normalized_admin2",
    "candidate_lgd_district_code", "candidate_district_name",
    "candidate_state_name", "candidate_status",
]


def normalize_name(value: str) -> str:
    """Normalize accents/punctuation and remove only generic district labels."""
    value = unicodedata.normalize("NFKD", value or "")
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    value = value.casefold()
    value = re.sub(r"[^a-z0-9]+", " ", value).strip()
    value = re.sub(r"^(?:district|dist|zilla|zila)\s+", "", value)
    value = re.sub(r"\s+(?:district|dist|zilla|zila)$", "", value)
    return " ".join(value.split())


def build_candidates(groups: list[dict], districts: list[dict]) -> tuple[list[dict], dict]:
    """Return review-only suggestions; never populate an assigned LGD code."""
    index: dict[tuple[str, str], list[dict]] = {}
    for district in districts:
        key = (
            normalize_name(district.get("state_name", "")),
            normalize_name(district.get("district_name", "")),
        )
        index.setdefault(key, []).append(district)

    output = []
    counts = {
        "input_groups": len(groups),
        "unique_exact_name_state_candidates": 0,
        "ambiguous_exact_name_state_candidates": 0,
        "no_exact_name_state_candidate": 0,
    }
    for group in groups:
        state = normalize_name(group.get("admin1_name", ""))
        name = normalize_name(group.get("admin2_name", ""))
        matches = index.get((state, name), [])
        row = {
            "admin1_name": group.get("admin1_name", ""),
            "admin2_code": group.get("admin2_code", ""),
            "admin2_name": group.get("admin2_name", ""),
            "record_count": group.get("record_count", ""),
            "normalized_state": state,
            "normalized_admin2": name,
            "candidate_lgd_district_code": "",
            "candidate_district_name": "",
            "candidate_state_name": "",
            "candidate_status": "",
        }
        if len(matches) == 1:
            match = matches[0]
            row.update({
                "candidate_lgd_district_code": match["lgd_district_code"],
                "candidate_district_name": match["district_name"],
                "candidate_state_name": match["state_name"],
                "candidate_status": "EXACT_NAME_AND_STATE_UNIQUE_CANDIDATE_NOT_ASSIGNED",
            })
            counts["unique_exact_name_state_candidates"] += 1
        elif len(matches) > 1:
            row["candidate_status"] = "AMBIGUOUS_EXACT_NAME_AND_STATE_REVIEW_REQUIRED"
            counts["ambiguous_exact_name_state_candidates"] += 1
        else:
            row["candidate_status"] = "NO_EXACT_NAME_AND_STATE_CANDIDATE"
            counts["no_exact_name_state_candidate"] += 1
        output.append(row)
    return output, counts


def generate(groups_path: Path = DEFAULT_GROUPS, lgd_path: Path = DEFAULT_LGD,
             output_path: Path = DEFAULT_OUTPUT) -> dict:
    with groups_path.open(encoding="utf-8", newline="") as handle:
        groups = list(csv.DictReader(handle))
    lgd = json.loads(lgd_path.read_text(encoding="utf-8"))
    rows, metrics = build_candidates(groups, lgd["districts"])
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    metrics["report_rows"] = len(rows)
    metrics["report_path"] = str(output_path.relative_to(ROOT)) if output_path.is_relative_to(ROOT) else str(output_path)
    metrics["assignment_policy"] = "CANDIDATES_ONLY_NO_LGD_CODES_ASSIGNED"
    return metrics


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--groups", type=Path, default=DEFAULT_GROUPS)
    parser.add_argument("--lgd", type=Path, default=DEFAULT_LGD)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    metrics = generate(args.groups, args.lgd, args.output)
    print("GeoNames/LGD crosswalk candidate audit: PASS — suggestions only; no IDs assigned")
    for key, value in metrics.items():
        print(f"{key}: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

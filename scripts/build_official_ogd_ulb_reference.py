#!/usr/bin/env python3
"""Build a reproducible urban-ULB reference from the official OGD LGD snapshot.

The source is a mixed local-body/coverage table. Only explicitly listed urban
local-body types are included; conflicting names/types are retained and flagged.
No district or BI-BUGS service coverage is inferred.
"""
from __future__ import annotations
import argparse, csv, gzip, hashlib, json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs/MASTER_SPECIFICATION/data"
SOURCE = "LGD_OGD_LOCAL_BODIES_API.csv.gz"
MASTER_OUT = "LGD_OGD_URBAN_LOCAL_BODIES_2026-12-26.csv.gz"
COVERAGE_OUT = "LGD_OGD_URBAN_LOCAL_BODY_COVERAGE_2026-12-26.csv.gz"
AUDIT_OUT = "LGD_OGD_URBAN_ULB_RECONCILIATION_2026-12-26.json"
URBAN_TYPES = {
    "Town Panchayat", "Municipality", "Municipal Corporations",
    "Notified Area Council", "Town Municipal Council",
    "City Municipal Council", "NCT Municipal Council",
}
MASTER_FIELDS = ["local_body_code", "state_code", "state_name_english",
                 "local_body_name_english_variants", "local_body_name_local_variants",
                 "local_body_type_names", "local_body_type_codes",
                 "coverage_row_count", "review_status"]
COVERAGE_FIELDS = ["state_code", "state_name_english", "local_body_code",
                   "local_body_name_english", "local_body_name_local",
                   "local_body_type_code", "local_body_type_name", "entity_code",
                   "entity_name", "entity_type", "coverage_type", "date_updated"]

def read_csv(path: Path):
    with gzip.open(path, "rt", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f)

def write_gzip_csv(path: Path, fields: list[str], rows: list[dict]):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, compresslevel=9, mtime=0) as gz:
            import io
            stream = io.TextIOWrapper(gz, encoding="utf-8", newline="")
            writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
            writer.writeheader(); writer.writerows(rows)
            stream.flush(); stream.detach()

def digest(path: Path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def build(data_dir: Path = DATA):
    source_path = data_dir / SOURCE
    source_manifest = json.loads((data_dir / "LGD_OGD_LOCAL_BODIES_API_MANIFEST.json").read_text(encoding="utf-8"))
    if digest(source_path) != source_manifest["output_sha256"]:
        raise ValueError("Official OGD source snapshot SHA-256 does not match its manifest")
    groups = defaultdict(list)
    type_rows = Counter()
    total = 0
    for row in read_csv(source_path):
        total += 1
        typ = row.get("localBodyTypeName", "").strip()
        if typ in URBAN_TYPES:
            code = row.get("localBodyCode", "").strip()
            if not code:
                raise ValueError("Urban local-body row has an empty localBodyCode")
            groups[code].append(row)
            type_rows[typ] += 1
    if total != source_manifest["imported_rows"]:
        raise ValueError(f"Source row count mismatch: read {total}, manifest says {source_manifest['imported_rows']}")

    master, coverage = [], []
    multi_name, multi_type, multi_state = [], [], []
    type_code_counts = Counter()
    for code, records in sorted(groups.items(), key=lambda x: x[0]):
        names = sorted({r.get("localBodyNameEnglish", "").strip() for r in records if r.get("localBodyNameEnglish", "").strip()})
        local_names = sorted({r.get("localBodyNameLocal", "").strip() for r in records if r.get("localBodyNameLocal", "").strip()})
        types = sorted({r.get("localBodyTypeName", "").strip() for r in records})
        type_codes = sorted({r.get("localBodyTypeCode", "").strip() for r in records if r.get("localBodyTypeCode", "").strip()})
        states = sorted({(r.get("stateCode", "").strip(), r.get("stateNameEnglish", "").strip()) for r in records})
        if len(states) != 1:
            multi_state.append({"local_body_code": code, "state_variants": states})
        if len(names) > 1:
            multi_name.append({"local_body_code": code, "name_variants": names})
        if len(types) > 1:
            multi_type.append({"local_body_code": code, "type_variants": types})
        type_code_counts.update(type_codes)
        state_code, state_name = states[0] if len(states) == 1 else ("", "")
        status = "REVIEW_REQUIRED" if len(names) > 1 or len(types) > 1 or len(states) != 1 else "CONSISTENT_SOURCE_VARIANTS"
        master.append({
            "local_body_code": code, "state_code": state_code, "state_name_english": state_name,
            "local_body_name_english_variants": " | ".join(names),
            "local_body_name_local_variants": " | ".join(local_names),
            "local_body_type_names": " | ".join(types),
            "local_body_type_codes": " | ".join(type_codes),
            "coverage_row_count": len(records), "review_status": status,
        })
        for r in records:
            coverage.append({
                "state_code": r.get("stateCode", "").strip(),
                "state_name_english": r.get("stateNameEnglish", "").strip(),
                "local_body_code": code,
                "local_body_name_english": r.get("localBodyNameEnglish", "").strip(),
                "local_body_name_local": r.get("localBodyNameLocal", "").strip(),
                "local_body_type_code": r.get("localBodyTypeCode", "").strip(),
                "local_body_type_name": r.get("localBodyTypeName", "").strip(),
                "entity_code": r.get("entityCode", "").strip(),
                "entity_name": r.get("entityName", "").strip(),
                "entity_type": r.get("entityType", "").strip(),
                "coverage_type": r.get("coverageType", "").strip(),
                "date_updated": r.get("date_updated", "").strip(),
            })

    master_path, coverage_path = data_dir / MASTER_OUT, data_dir / COVERAGE_OUT
    write_gzip_csv(master_path, MASTER_FIELDS, master)
    write_gzip_csv(coverage_path, COVERAGE_FIELDS, coverage)

    old_path = data_dir / "LGD_URBAN_LOCAL_BODIES_08Dec2026.csv.gz"
    old_codes, old_names = {}, {}
    if old_path.is_file():
        with gzip.open(old_path, "rt", encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                c = r.get("Local Body Code", "").strip()
                if c: old_codes[c] = r.get("Local Body Name (In English)", "").strip()
    new_names = {r["local_body_code"]: r["local_body_name_english_variants"] for r in master}
    old_set, new_set = set(old_codes), set(new_names)
    name_diff = sorted(c for c in old_set & new_set if old_codes[c].casefold() not in {x.casefold() for x in new_names[c].split(" | ")})
    audit = {
        "source_file": SOURCE,
        "source_resource_uuid": source_manifest["resource_uuid"],
        "source_updated_date": source_manifest["source_updated_date"],
        "source_total_rows": total,
        "urban_type_allowlist": sorted(URBAN_TYPES),
        "counts": {
            "urban_coverage_rows": len(coverage), "unique_urban_local_body_codes": len(master),
            "urban_type_row_counts": dict(sorted(type_rows.items())),
            "urban_type_unique_code_counts": {t: sum(t in r["local_body_type_names"].split(" | ") for r in master) for t in sorted(URBAN_TYPES)},
            "codes_with_multiple_english_names": len(multi_name),
            "codes_with_multiple_type_labels": len(multi_type),
            "codes_with_multiple_state_assignments": len(multi_state),
            "records_reconciled_to_2026_12_08_archive": bool(old_path.is_file()),
            "archive_unique_codes": len(old_set), "official_ogd_unique_codes": len(new_set),
            "codes_in_both_snapshots": len(old_set & new_set),
            "archive_only_codes": len(old_set - new_set), "ogd_only_codes": len(new_set - old_set),
            "matched_code_name_differences": len(name_diff),
        },
        "type_row_counts": dict(sorted(type_rows.items())),
        "multi_name_codes": multi_name, "multi_type_codes": multi_type,
        "multi_state_codes": multi_state, "matched_code_name_difference_codes": name_diff,
        "archive_only_codes": sorted(old_set - new_set), "ogd_only_codes": sorted(new_set - old_set),
        "interpretation": [
            "The OGD resource is a mixed local-government and coverage dataset; the urban allowlist is explicit and does not include rural bodies.",
            "The master output has one row per localBodyCode. Multiple source names/types are preserved as variants and flagged; no preferred spelling or type is guessed.",
            "The coverage output preserves source coverage rows; entityCode/entityType are not silently converted to district mappings.",
            "The 2026-12-08 archive and 2026-12-26 OGD resource are different snapshots; code differences are review items, not assumed additions/deletions.",
            "This reference data does not activate BI-BUGS service coverage in any location.",
        ],
        "outputs": {
            MASTER_OUT: {"rows": len(master), "bytes": master_path.stat().st_size, "sha256": digest(master_path)},
            COVERAGE_OUT: {"rows": len(coverage), "bytes": coverage_path.stat().st_size, "sha256": digest(coverage_path)},
        },
    }
    (data_dir / AUDIT_OUT).write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return audit

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data-dir", type=Path, default=DATA)
    args = ap.parse_args()
    audit = build(args.data_dir)
    print("Official OGD urban ULB build: PASS")
    print(json.dumps(audit["counts"], ensure_ascii=False, indent=2))
    print("Audit:", AUDIT_OUT)
    print("API key: not required, stored, or printed")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

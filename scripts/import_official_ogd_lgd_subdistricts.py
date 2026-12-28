#!/usr/bin/env python3
"""Import the dedicated official OGD LGD Sub-Districts resource.

Uses DATA_GOV_IN_API_KEY from the environment. The key is never stored or printed.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts import import_official_ogd_lgd_local_bodies as importer
RESOURCE_UUID = "6be51a29-876a-403a-a6da-42fde795e751"
RESOURCE_PAGE = "https://www.data.gov.in/resource/local-government-directory-lgd-sub-districts"
RESOURCE_TITLE = "Local Government Directory (LGD) - Sub-Districts"
DEFAULT_OUTPUT = ROOT / "docs/MASTER_SPECIFICATION/data/LGD_OGD_LGD_SUBDISTRICTS_2026-12-28.csv.gz"
DEFAULT_MANIFEST = ROOT / "docs/MASTER_SPECIFICATION/data/LGD_OGD_LGD_SUBDISTRICTS_2026-12-28_MANIFEST.json"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--page-limit", type=int, default=importer.PAGE_LIMIT)
    args = parser.parse_args()
    api_key = os.environ.get("DATA_GOV_IN_API_KEY", "")
    if not api_key:
        raise SystemExit("Set DATA_GOV_IN_API_KEY in the environment; the key is not stored in the repository.")

    importer.RESOURCE_UUID = RESOURCE_UUID
    importer.RESOURCE_PAGE = RESOURCE_PAGE
    importer.API_BASE = f"https://api.data.gov.in/resource/{RESOURCE_UUID}"
    result = importer.download_snapshot(
        api_key, args.output, args.manifest, page_limit=args.page_limit
    )
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    manifest["resource_title"] = RESOURCE_TITLE
    manifest["resource_uuid"] = RESOURCE_UUID
    manifest["resource_page"] = RESOURCE_PAGE
    manifest["api_endpoint"] = importer.API_BASE
    manifest["limitations"] = [
        "Sub-District records are official source reference data, not BI-BUGS service coverage.",
        "Preserve source codes and parent district codes; do not infer missing mappings.",
        "Validate state/district parent integrity and licensing before public selector use.",
        "Sub-District hierarchy alone does not supply Ward records.",
    ]
    args.manifest.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print("Official OGD LGD Sub-Districts import: PASS")
    for key in ("source_updated_date", "source_total_records", "imported_rows", "page_count", "output_bytes", "output_sha256"):
        print(f"{key}: {manifest[key]}")
    print(f"snapshot: {manifest['output_path']}")
    print("API key: not stored or printed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

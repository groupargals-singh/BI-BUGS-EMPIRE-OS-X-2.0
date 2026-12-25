#!/usr/bin/env python3
"""Import official OGD LGD Local Bodies API into a checksummed CSV snapshot.

Set DATA_GOV_IN_API_KEY in the environment. Never store or print the key.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import io
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
RESOURCE_UUID = "1a6c26ed-d67c-40ea-aa20-d38d35f341a5"
RESOURCE_PAGE = "https://www.data.gov.in/resource/local-government-directory-lgd-local-bodies"
API_BASE = f"https://api.data.gov.in/resource/{RESOURCE_UUID}"
DEFAULT_OUTPUT = ROOT / "docs/MASTER_SPECIFICATION/data/LGD_OGD_LOCAL_BODIES_API.csv.gz"
DEFAULT_MANIFEST = ROOT / "docs/MASTER_SPECIFICATION/data/LGD_OGD_LOCAL_BODIES_API_MANIFEST.json"
PAGE_LIMIT = 10000


def request_page(api_key: str, offset: int, limit: int = PAGE_LIMIT,
                 opener: Callable = urlopen) -> dict:
    query = urlencode({
        "api-key": api_key,
        "format": "json",
        "offset": offset,
        "limit": limit,
    })
    request = Request(
        f"{API_BASE}?{query}",
        headers={"User-Agent": "BI-BUGS-EMPIRE-OS-X-2.0/1.0 (open-data reference import)"},
    )
    with opener(request, timeout=90) as response:
        payload = json.loads(response.read().decode("utf-8"))
    if not isinstance(payload, dict) or not isinstance(payload.get("records"), list):
        raise ValueError("OGD API response does not contain a records array")
    return payload


def _fetch_with_retry(fetch: Callable, offset: int, limit: int,
                      sleep: Callable[[float], None], attempts: int = 5) -> dict:
    last_error = None
    for attempt in range(attempts):
        try:
            return fetch(offset, limit)
        except Exception as exc:
            last_error = exc
            if attempt + 1 == attempts:
                break
            sleep(min(2 ** attempt, 16))
    raise RuntimeError(f"OGD API page at offset {offset} failed after {attempts} attempts") from last_error


def download_snapshot(api_key: str, output_path: Path = DEFAULT_OUTPUT,
                      manifest_path: Path = DEFAULT_MANIFEST,
                      fetch_page: Callable | None = None,
                      page_limit: int = PAGE_LIMIT,
                      sleep: Callable[[float], None] = time.sleep,
                      progress: Callable[[str], None] = print) -> dict:
    if not api_key or not api_key.strip():
        raise ValueError("Set DATA_GOV_IN_API_KEY; the key is not stored in the repository")
    if not 1 <= page_limit <= PAGE_LIMIT:
        raise ValueError(f"page_limit must be between 1 and {PAGE_LIMIT}")
    fetch = fetch_page or (lambda offset, limit: request_page(api_key, offset, limit))
    first = _fetch_with_retry(fetch, 0, page_limit, sleep)
    total = int(first.get("total", -1))
    if total < 1:
        raise ValueError(f"Unexpected OGD API total: {first.get('total')!r}")
    fields = [str(field["id"]) for field in first.get("field", []) if field.get("id")]
    if not fields:
        fields = list(first["records"][0].keys())
    output_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    temp_output = output_path.with_name(output_path.name + ".part")
    temp_manifest = manifest_path.with_name(manifest_path.name + ".part")
    row_count = 0
    page_count = 0
    updated_date = first.get("updated_date")
    sha256 = hashlib.sha256()

    try:
        with temp_output.open("wb") as raw:
            with gzip.GzipFile(fileobj=raw, mode="wb", filename="", mtime=0) as compressed:
                text_stream = io.TextIOWrapper(compressed, encoding="utf-8", newline="", write_through=True)
                writer = csv.DictWriter(text_stream, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
                writer.writeheader()
                offset = 0
                payload = first
                while offset < total:
                    if offset:
                        payload = _fetch_with_retry(fetch, offset, page_limit, sleep)
                    if int(payload.get("total", -1)) != total:
                        raise ValueError("OGD API total changed during pagination; partial snapshot discarded")
                    if payload.get("updated_date") != updated_date:
                        raise ValueError("OGD API updated_date changed during pagination; partial snapshot discarded")
                    records = payload.get("records", [])
                    if not records:
                        raise ValueError(f"OGD API returned no records before total was reached (offset={offset})")
                    for record in records:
                        writer.writerow(record)
                        row_count += 1
                    page_count += 1
                    offset += len(records)
                    text_stream.flush()
                    progress(f"Fetched {row_count}/{total} records ({page_count} pages)")
                    if offset < total and len(records) < page_limit:
                        raise ValueError("OGD API returned a short page before the declared total")
                    if offset < total:
                        sleep(0.15)
                text_stream.flush()
                text_stream.detach()

        with temp_output.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                sha256.update(chunk)

        manifest = {
            "source": "Open Government Data (OGD) Platform India",
            "publisher": "Ministry of Panchayati Raj, Government of India",
            "resource_title": "Local Government Directory (LGD) - Local Bodies",
            "resource_uuid": RESOURCE_UUID,
            "resource_page": RESOURCE_PAGE,
            "api_endpoint": API_BASE,
            "api_key_storage": "NOT STORED; supplied via DATA_GOV_IN_API_KEY environment variable",
            "retrieved_utc": datetime.now(timezone.utc).isoformat(),
            "source_updated_date": updated_date,
            "source_total_records": total,
            "imported_rows": row_count,
            "page_limit": page_limit,
            "page_count": page_count,
            "fields": fields,
            "output_path": str(output_path.relative_to(ROOT)) if output_path.is_relative_to(ROOT) else str(output_path),
            "output_bytes": temp_output.stat().st_size,
            "output_sha256": sha256.hexdigest(),
            "license_reference": "Government Open Data License - India (MeitY Gazette notification, 10 February 2017); apply only to the published shareable OGD resource and comply with attribution/exclusions.",
            "attribution_required": True,
            "no_endorsement_required": True,
            "limitations": [
                "LGD administrative coverage is not BI-BUGS service coverage.",
                "Do not treat every localBodyTypeName as an urban local body.",
                "Do not publish provider logos or official symbols under this dataset license.",
                "Validate record types and anomalies before creating any public selector.",
            ],
        }
        temp_manifest.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        os.replace(temp_output, output_path)
        os.replace(temp_manifest, manifest_path)
        return manifest
    except Exception:
        temp_output.unlink(missing_ok=True)
        temp_manifest.unlink(missing_ok=True)
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--page-limit", type=int, default=PAGE_LIMIT)
    args = parser.parse_args()
    api_key = os.environ.get("DATA_GOV_IN_API_KEY", "")
    result = download_snapshot(api_key, args.output, args.manifest, page_limit=args.page_limit)
    print("Official OGD LGD Local Bodies API import: PASS")
    for key in ("source_updated_date", "source_total_records", "imported_rows", "page_count", "output_bytes", "output_sha256"):
        print(f"{key}: {result[key]}")
    print(f"snapshot: {result['output_path']}")
    print("API key: not stored or printed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Create a non-authoritative review inventory of unmatched GeoNames district crosswalks."""
from __future__ import annotations
import argparse, csv, gzip, json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'docs' / 'MASTER_SPECIFICATION' / 'data'
DEFAULT_SOURCE = DATA / 'INDIA_POPULATED_PLACES.tsv.gz'
DEFAULT_OUTPUT = DATA / 'LOCATION_CROSSWALK_GAP_AUDIT.csv'
FIELDS = ['admin1_name', 'admin2_code', 'admin2_name', 'record_count', 'feature_code_counts', 'crosswalk_status']

def summarize_unmatched(rows):
    """Group rows with no LGD district ID; never infer or assign a district."""
    groups = {}
    no_state = 0
    total = 0
    for row in rows:
        if row.get('lgd_district_code'):
            continue
        total += 1
        if not row.get('lgd_state_code'):
            no_state += 1
        key = (row.get('admin1_name', ''), row.get('admin2_code', ''), row.get('admin2_name', ''))
        item = groups.setdefault(key, Counter())
        item[row.get('feature_code', '')] += 1
    output = []
    for (state, code, name), counts in sorted(groups.items(), key=lambda item: (-sum(item[1].values()), item[0])):
        output.append({
            'admin1_name': state,
            'admin2_code': code,
            'admin2_name': name,
            'record_count': sum(counts.values()),
            'feature_code_counts': json.dumps(dict(sorted(counts.items())), ensure_ascii=False, separators=(',', ':')),
            'crosswalk_status': 'UNRESOLVED_REVIEW_REQUIRED',
        })
    return output, {'unmatched_district_records': total, 'unmatched_without_state_crosswalk': no_state,
                    'unmatched_with_state_only': total - no_state, 'unmatched_admin2_groups': len(output)}

def audit(source: Path = DEFAULT_SOURCE, output: Path = DEFAULT_OUTPUT):
    with gzip.open(source, 'rt', encoding='utf-8', newline='') as handle:
        rows, metrics = summarize_unmatched(csv.DictReader(handle, delimiter='\t'))
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    metrics['report_rows'] = len(rows)
    metrics['report_path'] = str(output.relative_to(ROOT)) if output.is_relative_to(ROOT) else str(output)
    return metrics

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=DEFAULT_SOURCE)
    parser.add_argument('--output', type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    metrics = audit(args.source, args.output)
    print('Location crosswalk gap audit: PASS — inventory generated; mappings remain unresolved')
    for key, value in metrics.items():
        print(f'{key}: {value}')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())

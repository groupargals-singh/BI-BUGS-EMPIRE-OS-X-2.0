#!/usr/bin/env python3
"""Build a traceable LGD ULB-to-district reference crosswalk from archived CSV snapshots."""
from __future__ import annotations
import argparse, csv, gzip, hashlib, json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'docs' / 'MASTER_SPECIFICATION' / 'data'
MASTER = DATA / 'LGD_URBAN_LOCAL_BODIES_08Dec2026.csv.gz'
COVERAGE = DATA / 'LGD_STATEWISE_ULBS_COVERAGE_08Dec2026.csv.gz'
CROSSWALK = DATA / 'LGD_ULB_DISTRICT_CROSSWALK_08Dec2026.csv.gz'
AUDIT = DATA / 'LGD_ULB_RECONCILIATION_AUDIT_08Dec2026.json'

MASTER_FIELDS = ['State Code','State Name','Local Body Code','Local Body Version','Local Body Name (In English)','Local Body Name (In Local)','Localbody Type Code','Census 2011 Code']
COVERAGE_FIELDS = ['State Name (In English)','Local Body Code','Local Body Name (In English)','Census 2011 Code','District Code','District Name (In English)','Subdistrict Code','Subdistrict Name (In English)','Village Code','Village Name (In English)']
OUTPUT_FIELDS = ['lgd_state_code','state_name','district_code','district_name','local_body_code','local_body_name','local_body_name_local','local_body_type_code','local_body_census_2011_code','master_match_status','district_match_status','coverage_row_count','distinct_subdistrict_count','distinct_village_count']

def read_gzip_csv(path: Path) -> list[dict[str,str]]:
    with gzip.open(path, 'rt', encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))

def normalize(value: str) -> str:
    return ' '.join((value or '').strip().casefold().split())

def build(data_dir: Path = DATA) -> dict:
    master_rows = read_gzip_csv(data_dir / MASTER.name)
    coverage_rows = read_gzip_csv(data_dir / COVERAGE.name)
    lgd = json.loads((data_dir / 'INDIA_LGD_STATES_DISTRICTS.json').read_text(encoding='utf-8'))
    master_by_code = {}
    errors = []
    for row in master_rows:
        code = row.get('Local Body Code', '').strip()
        if not code or code in master_by_code:
            errors.append(f'missing/duplicate ULB master code: {code!r}')
        master_by_code[code] = row
    state_by_name = {normalize(row['state_name']): row for row in lgd['state_uts']}
    district_by_code = {str(row['lgd_district_code']): row for row in lgd['districts']}
    groups: dict[tuple[str,str], list[dict[str,str]]] = defaultdict(list)
    coverage_only = set()
    master_name_mismatches = []
    master_state_mismatches = []
    missing_required = 0
    for row in coverage_rows:
        code = row.get('Local Body Code', '').strip()
        district_code = row.get('District Code', '').strip()
        if not code or not district_code:
            missing_required += 1
            continue
        groups[(code, district_code)].append(row)
        master = master_by_code.get(code)
        if not master:
            coverage_only.add(code)
            continue
        if normalize(master.get('Local Body Name (In English)', '')) != normalize(row.get('Local Body Name (In English)', '')):
            master_name_mismatches.append({'local_body_code':code,'master_name':master.get('Local Body Name (In English)',''),'coverage_name':row.get('Local Body Name (In English)','')})
        if normalize(master.get('State Name','')) != normalize(row.get('State Name (In English)','')):
            master_state_mismatches.append({'local_body_code':code,'master_state':master.get('State Name',''),'coverage_state':row.get('State Name (In English)','')})
    output = []
    unmatched_district_rows = 0
    unmatched_district_codes = defaultdict(lambda: {'district_name':'','state_name':'','coverage_rows':0,'ulb_codes':set()})
    state_mismatches = []
    district_name_mismatches = []
    for (ulb_code, district_code), records in sorted(groups.items(), key=lambda item:(item[0][1], item[0][0])):
        first = records[0]
        master = master_by_code.get(ulb_code)
        state_name = first.get('State Name (In English)','').strip()
        state = state_by_name.get(normalize(state_name))
        district = district_by_code.get(district_code)
        district_status = 'CURRENT_OFFICIAL_LGD_MATCH'
        if not district:
            district_status = 'NOT_IN_CURRENT_OFFICIAL_LGD_SNAPSHOT_REVIEW_REQUIRED'
            unmatched_district_rows += sum(1 for r in records)
            bucket = unmatched_district_codes[district_code]
            bucket['district_name'] = first.get('District Name (In English)','')
            bucket['state_name'] = state_name
            bucket['coverage_rows'] += len(records)
            bucket['ulb_codes'].add(ulb_code)
        elif normalize(district['district_name']) != normalize(first.get('District Name (In English)','')):
            district_status = 'DISTRICT_NAME_MISMATCH_REVIEW_REQUIRED'
            district_name_mismatches.append({'district_code':district_code,'coverage_name':first.get('District Name (In English)',''),'official_name':district['district_name']})
        elif not state or district['lgd_state_code'] != state['lgd_state_code']:
            district_status = 'DISTRICT_STATE_MISMATCH_REVIEW_REQUIRED'
            state_mismatches.append({'district_code':district_code,'coverage_state':state_name,'official_state':district['state_name']})
        if not state:
            state_mismatches.append({'district_code':district_code,'coverage_state':state_name,'issue':'STATE_NAME_NOT_FOUND_IN_CURRENT_LGD'})
        subdistricts = {r.get('Subdistrict Code','').strip() for r in records if r.get('Subdistrict Code','').strip()}
        villages = {r.get('Village Code','').strip() for r in records if r.get('Village Code','').strip()}
        output.append({
            'lgd_state_code': state['lgd_state_code'] if state else (master.get('State Code','') if master else ''),
            'state_name': state_name,
            'district_code': district_code,
            'district_name': first.get('District Name (In English)','').strip(),
            'local_body_code': ulb_code,
            'local_body_name': master.get('Local Body Name (In English)','').strip() if master else first.get('Local Body Name (In English)','').strip(),
            'local_body_name_local': master.get('Local Body Name (In Local)','').strip() if master else '',
            'local_body_type_code': master.get('Localbody Type Code','').strip() if master else '',
            'local_body_census_2011_code': master.get('Census 2011 Code','').strip() if master else first.get('Census 2011 Code','').strip(),
            'master_match_status': 'MATCHED_CURRENT_ULB_MASTER' if master else 'COVERAGE_ONLY_NO_CURRENT_MASTER_MATCH',
            'district_match_status': district_status,
            'coverage_row_count': len(records),
            'distinct_subdistrict_count': len(subdistricts),
            'distinct_village_count': len(villages),
        })
    if errors:
        raise ValueError('; '.join(errors))
    with (data_dir / CROSSWALK.name).open('wb') as raw_handle:
        with gzip.GzipFile(filename='', mode='wb', fileobj=raw_handle, compresslevel=9, mtime=0) as compressed:
            import io
            text_handle = io.TextIOWrapper(compressed, encoding='utf-8', newline='')
            writer = csv.DictWriter(text_handle, fieldnames=OUTPUT_FIELDS, lineterminator='\n')
            writer.writeheader(); writer.writerows(output)
            text_handle.flush()
    master_codes = set(master_by_code)
    coverage_codes = {r.get('Local Body Code','').strip() for r in coverage_rows if r.get('Local Body Code','').strip()}
    coverage_district_codes = {r.get('District Code','').strip() for r in coverage_rows if r.get('District Code','').strip()}
    official_district_codes = set(district_by_code)
    official_districts_without_coverage = [
        {'district_code': str(d['lgd_district_code']), 'district_name': d['district_name'],
         'state_code': str(d['lgd_state_code']), 'state_name': d['state_name']}
        for d in lgd['districts'] if str(d['lgd_district_code']) not in coverage_district_codes
    ]
    audit = {
        'snapshot_date': '2026-12-08',
        'master_source_file': MASTER.name,
        'coverage_source_file': COVERAGE.name,
        'current_official_lgd_reference_retrieved_utc': lgd.get('retrieved_utc'),
        'source_boundary': 'ULB master and coverage rows are from a third-party archive of LGD source reports; the current State/UT and district reference is fetched directly from the official LGD public directory. The archive is not represented as a direct OGD download.',
        'counts': {
            'ulb_master_rows': len(master_rows), 'unique_ulb_master_codes': len(master_codes),
            'coverage_rows': len(coverage_rows), 'unique_coverage_ulb_codes': len(coverage_codes),
            'unique_ulb_district_pairs': len(output), 'unique_district_codes_in_coverage': len(coverage_district_codes),
            'current_official_districts_with_coverage': len(official_district_codes & coverage_district_codes),
            'current_official_districts_without_coverage': len(official_district_codes - coverage_district_codes),
            'master_ulbs_without_coverage': len(master_codes - coverage_codes),
            'coverage_ulbs_without_master': len(coverage_codes - master_codes),
            'unmatched_current_official_district_coverage_rows': unmatched_district_rows,
            'unmatched_current_official_district_codes': len(unmatched_district_codes),
            'name_mismatches_between_master_and_coverage': len(master_name_mismatches),
            'state_mismatches_between_master_and_coverage': len(master_state_mismatches),
            'district_name_mismatches_against_current_official_lgd': len(district_name_mismatches),
            'district_state_mismatches_against_current_official_lgd': len(state_mismatches),
            'coverage_rows_missing_ulb_or_district_code': missing_required,
        },
        'unmatched_district_codes': [dict(code=code, **{k:(sorted(v) if isinstance(v,set) else v) for k,v in details.items()}) for code,details in sorted(unmatched_district_codes.items())],
        'current_official_districts_without_coverage': official_districts_without_coverage,
        'master_ulbs_without_coverage_codes': sorted(master_codes - coverage_codes),
        'coverage_ulbs_without_master_codes': sorted(coverage_codes - master_codes),
        'master_coverage_name_mismatches': master_name_mismatches,
        'master_coverage_state_mismatches': master_state_mismatches,
        'district_name_mismatches': district_name_mismatches,
        'district_state_mismatches': state_mismatches,
        'interpretation': [
            'A coverage row is a reported LGD ULB-to-land-region association; one ULB can cover multiple villages and districts.',
            'Do not interpret every village or subdistrict association as a separate city or service area.',
            'A coverage district code absent from the current direct LGD district reference is unresolved; do not infer a replacement code.',
            'Coverage-only ULB codes are retained in the audit but are not silently added to the current ULB master.',
            'Master ULBs without a coverage row remain in the master but have no verified district mapping in this snapshot.',
            'This directory is reference data only and does not approve BI-BUGS service availability in any location.',
        ],
    }
    audit_path = data_dir / AUDIT.name
    audit_path.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    def file_digest(path: Path) -> str:
        digest = hashlib.sha256()
        with path.open('rb') as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                digest.update(chunk)
        return digest.hexdigest()

    source_manifest_path = data_dir / 'LGD_ULB_SOURCE_SNAPSHOT_MANIFEST.json'
    if source_manifest_path.is_file():
        source_manifest = json.loads(source_manifest_path.read_text(encoding='utf-8'))
        for record in source_manifest.get('outputs', []):
            output_path = data_dir / record['filename']
            if output_path.is_file():
                record['bytes'] = output_path.stat().st_size
                record['sha256'] = file_digest(output_path)
        source_manifest['metrics'] = audit['counts']
        source_manifest_path.write_text(json.dumps(source_manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    general_manifest_path = data_dir / 'LOCATION_DATA_SOURCE_MANIFEST.json'
    if general_manifest_path.is_file():
        general = json.loads(general_manifest_path.read_text(encoding='utf-8'))
        records = {
            'lgd_urban_local_bodies': (MASTER.name, len(master_rows)),
            'lgd_statewise_ulbs_coverage': (COVERAGE.name, len(coverage_rows)),
            'lgd_ulb_district_crosswalk': (CROSSWALK.name, len(output)),
            'lgd_ulb_reconciliation_audit': (AUDIT.name, 1),
        }
        for key, (filename, count) in records.items():
            output_path = data_dir / filename
            entry = general.get('datasets', {}).get(key)
            if entry is not None:
                entry.update({'record_count': count, 'output_bytes': output_path.stat().st_size,
                              'output_sha256': file_digest(output_path)})
                if key == 'lgd_ulb_district_crosswalk':
                    entry.update({'current_official_districts_with_coverage': audit['counts']['current_official_districts_with_coverage'],
                                  'current_official_districts_without_coverage': audit['counts']['current_official_districts_without_coverage'],
                                  'unmatched_current_lgd_district_codes': audit['counts']['unmatched_current_official_district_codes'],
                                  'unmatched_coverage_rows': audit['counts']['unmatched_current_official_district_coverage_rows']})
        source_entry = general.get('datasets', {}).get('lgd_ulb_source_snapshot_manifest')
        if source_entry is not None:
            source_entry.update({'output_bytes': source_manifest_path.stat().st_size if source_manifest_path.exists() else 0,
                                 'output_sha256': file_digest(source_manifest_path) if source_manifest_path.exists() else ''})
        general_manifest_path.write_text(json.dumps(general, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return audit

def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('--data-dir',type=Path,default=DATA); args=parser.parse_args()
    result=build(args.data_dir); print('LGD ULB crosswalk build: PASS — review exceptions retained, no district inference')
    print(json.dumps(result['counts'],indent=2)); print('Audit:',AUDIT.name); print('Crosswalk:',CROSSWALK.name)
    return 0
if __name__=='__main__': raise SystemExit(main())

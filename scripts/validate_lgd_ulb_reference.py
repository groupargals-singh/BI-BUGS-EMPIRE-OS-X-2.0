#!/usr/bin/env python3
"""Strict validation for archived LGD Urban Local Body and district coverage references."""
from __future__ import annotations
import argparse, csv, gzip, hashlib, json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'docs'/'MASTER_SPECIFICATION'/'data'
EXPECTED={'ulb_master_rows':5050,'unique_ulb_master_codes':5050,'coverage_rows':35416,'unique_coverage_ulb_codes':5098,
          'unique_ulb_district_pairs':5136,'unique_district_codes_in_coverage':753,'current_official_districts_with_coverage':741,'current_official_districts_without_coverage':29,'master_ulbs_without_coverage':12,
          'coverage_ulbs_without_master':60,'unmatched_current_official_district_coverage_rows':92,
          'unmatched_current_official_district_codes':12,'name_mismatches_between_master_and_coverage':0,
          'state_mismatches_between_master_and_coverage':0,'district_name_mismatches_against_current_official_lgd':0,
          'district_state_mismatches_against_current_official_lgd':0,'coverage_rows_missing_ulb_or_district_code':0}

def sha256(path:Path)->str:
 h=hashlib.sha256()
 with path.open('rb') as f:
  for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
 return h.hexdigest()

def validate(data_dir:Path=DATA)->tuple[list[str],dict]:
 errors=[];metrics={}
 try:
  audit=json.loads((data_dir/'LGD_ULB_RECONCILIATION_AUDIT_08Dec2026.json').read_text(encoding='utf-8'))
  source=json.loads((data_dir/'LGD_ULB_SOURCE_SNAPSHOT_MANIFEST.json').read_text(encoding='utf-8'))
  lgd=json.loads((data_dir/'INDIA_LGD_STATES_DISTRICTS.json').read_text(encoding='utf-8'))
 except Exception as exc:return [f'Cannot read LGD ULB audit/source/current LGD JSON: {exc}'],metrics
 counts=audit.get('counts',{})
 for key,value in EXPECTED.items():
  if counts.get(key)!=value:errors.append(f'{key}: expected {value}, found {counts.get(key)}')
 if audit.get('snapshot_date')!='2026-12-08':errors.append('Unexpected archived ULB snapshot date')
 if len(lgd.get('state_uts',[]))!=36 or len(lgd.get('districts',[]))!=770:errors.append('Current direct LGD hierarchy must contain 36 State/UTs and 770 districts in this verified snapshot')
 district_codes={str(x['lgd_district_code']):x for x in lgd.get('districts',[])}
 if len(district_codes)!=len(lgd.get('districts',[])):errors.append('Duplicate current official LGD district codes')
 try:
  with gzip.open(data_dir/'LGD_URBAN_LOCAL_BODIES_08Dec2026.csv.gz','rt',encoding='utf-8-sig',newline='') as f: master=list(csv.DictReader(f))
  with gzip.open(data_dir/'LGD_STATEWISE_ULBS_COVERAGE_08Dec2026.csv.gz','rt',encoding='utf-8-sig',newline='') as f: coverage=list(csv.DictReader(f))
  with gzip.open(data_dir/'LGD_ULB_DISTRICT_CROSSWALK_08Dec2026.csv.gz','rt',encoding='utf-8',newline='') as f: crosswalk=list(csv.DictReader(f))
 except Exception as exc:return errors+[f'Cannot read compressed LGD ULB source/output: {exc}'],metrics
 master_codes=[r.get('Local Body Code','').strip() for r in master]
 if len(master)!=5050 or len(set(master_codes))!=5050:errors.append('ULB master row/code count or uniqueness check failed')
 if len(coverage)!=35416:errors.append(f'Coverage row count expected 35416, found {len(coverage)}')
 pairs=[(r.get('local_body_code',''),r.get('district_code','')) for r in crosswalk]
 if len(crosswalk)!=5136 or len(set(pairs))!=len(pairs):errors.append('Crosswalk pair count/uniqueness check failed')
 if any(not a or not b for a,b in pairs):errors.append('Crosswalk contains missing ULB/district codes')
 if any(r.get('district_match_status') not in {'CURRENT_OFFICIAL_LGD_MATCH','NOT_IN_CURRENT_OFFICIAL_LGD_SNAPSHOT_REVIEW_REQUIRED','DISTRICT_NAME_MISMATCH_REVIEW_REQUIRED','DISTRICT_STATE_MISMATCH_REVIEW_REQUIRED'} for r in crosswalk):errors.append('Crosswalk contains an unknown district status')
 for row in crosswalk:
  code=row['district_code'];status=row['district_match_status']
  if status=='CURRENT_OFFICIAL_LGD_MATCH' and code not in district_codes:errors.append(f'Crosswalk incorrectly marks unknown district {code} as official match');break
  if status=='NOT_IN_CURRENT_OFFICIAL_LGD_SNAPSHOT_REVIEW_REQUIRED' and code in district_codes:errors.append(f'Crosswalk incorrectly marks current district {code} as unresolved');break
 unmatched={str(x['code']) for x in audit.get('unmatched_district_codes',[])}
 if len(unmatched)!=12 or any(code in district_codes for code in unmatched):errors.append('Unmatched district exception list is not consistent with current official LGD')
 missing_coverage=audit.get('current_official_districts_without_coverage',[])
 if len(missing_coverage)!=29 or any(str(x.get('district_code')) not in district_codes for x in missing_coverage):errors.append('Current official districts without a coverage row are not fully/accurately enumerated')
 metrics.update({'official_lgd_state_ut_count':len(lgd.get('state_uts',[])),'official_lgd_district_count':len(district_codes),
                 'ulb_master_rows':len(master),'coverage_rows':len(coverage),'ulb_district_pairs':len(crosswalk),
                 'district_codes_not_in_current_official_lgd':len(unmatched),'unmatched_coverage_rows':counts.get('unmatched_current_official_district_coverage_rows'),
                 'official_districts_without_coverage_rows':len(missing_coverage),
                 'coverage_only_ulb_codes':counts.get('coverage_ulbs_without_master'),'master_only_ulb_codes':counts.get('master_ulbs_without_coverage')})
 for archive in source.get('archives',[]):
  path=data_dir/'source_archives'/'lgd_2026_12_08'/archive['filename']
  if not path.is_file():errors.append(f'Missing source archive: {archive["filename"]}')
  elif path.stat().st_size!=archive['bytes'] or sha256(path)!=archive['sha256']:errors.append(f'Source archive size/SHA-256 mismatch: {archive["filename"]}')
 for record in source.get('outputs',[]):
  path=data_dir/record['filename']
  if not path.is_file():errors.append(f'Missing output: {record["filename"]}')
  elif path.stat().st_size!=record['bytes'] or sha256(path)!=record['sha256']:errors.append(f'Output size/SHA-256 mismatch: {record["filename"]}')
 return errors,metrics

def main()->int:
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--strict',action='store_true');ap.add_argument('--data-dir',type=Path,default=DATA);args=ap.parse_args()
 errors,metrics=validate(args.data_dir);print('LGD ULB reference validation:','PASS' if not errors else 'FAIL')
 for k,v in metrics.items():print(f'{k}: {v}')
 print('Boundary: ULB coverage is source-derived, not direct OGD; unmatched codes are retained for review and do not establish service coverage.')
 for e in errors:print('ERROR:',e)
 return 1 if args.strict and errors else 0
if __name__=='__main__':sys.exit(main())

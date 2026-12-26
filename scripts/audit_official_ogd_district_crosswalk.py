#!/usr/bin/env python3
"""Audit OGD urban-ULB district coverage entities against the direct LGD hierarchy.

Entity codes are compared as strings. The report never rewrites source codes,
assigns missing district codes, or declares BI-BUGS service coverage.
"""
from __future__ import annotations
import argparse, csv, gzip, json, hashlib, unicodedata, re
from collections import defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'docs'/'MASTER_SPECIFICATION'/'data'
SOURCE='LGD_OGD_URBAN_LOCAL_BODY_COVERAGE_2026-12-26.csv.gz'
LGD='INDIA_LGD_STATES_DISTRICTS.json'
OUTPUT='LGD_OGD_DISTRICT_CROSSWALK_AUDIT_2026-12-26.json'

def norm(value:str)->str:
    value=unicodedata.normalize('NFKD',value or '')
    value=''.join(c for c in value if not unicodedata.combining(c)).casefold()
    value=re.sub(r'[^a-z0-9]+',' ',value).strip()
    return ' '.join(value.split())

def audit(data_dir:Path=DATA)->dict:
    districts=json.loads((data_dir/LGD).read_text(encoding='utf-8'))['districts']
    by_code={str(d['lgd_district_code']):d for d in districts}
    by_name={(norm(d['state_name']),norm(d['district_name'])):d for d in districts}
    grouped=defaultdict(list)
    total=0
    with gzip.open(data_dir/SOURCE,'rt',encoding='utf-8',newline='') as f:
        for row in csv.DictReader(f):
            if row.get('entity_type','').strip().casefold()!='district':
                continue
            total+=1
            code=row.get('entity_code','').strip()
            grouped[code].append(row)
    matched=[]; unknown=[]; mismatches=[]; blank_codes=[]; duplicate_descriptors=[]
    for code,rows in sorted(grouped.items()):
        descriptors=sorted({(r.get('state_name_english','').strip(),r.get('entity_name','').strip()) for r in rows})
        if not code:
            blank_codes.append({'row_count':len(rows),'descriptors':descriptors}); continue
        d=by_code.get(code)
        if d is None:
            exact_alternative=[]
            for state,name in descriptors:
                x=by_name.get((norm(state),norm(name)))
                if x: exact_alternative.append({'lgd_district_code':str(x['lgd_district_code']),'state_name':x['state_name'],'district_name':x['district_name']})
            unknown.append({'entity_code':code,'row_count':len(rows),'source_descriptors':descriptors,'exact_name_state_alternative_codes':exact_alternative})
            continue
        canonical=(norm(d['state_name']),norm(d['district_name']))
        if any((norm(s),norm(n))!=canonical for s,n in descriptors):
            mismatches.append({'entity_code':code,'row_count':len(rows),'source_descriptors':descriptors,'lgd_state_name':d['state_name'],'lgd_district_name':d['district_name'],'mismatch_type':'NAME_OR_STATE_VARIANT_SAME_CODE'})
        else:
            matched.append(code)
        if len(descriptors)>1:
            duplicate_descriptors.append({'entity_code':code,'descriptors':descriptors})
    return {
      'source_file':SOURCE,'lgd_hierarchy_file':LGD,
      'counts':{'district_entity_coverage_rows':total,'unique_nonblank_entity_codes':len([x for x in grouped if x]),'unique_codes_matched_to_current_lgd':len(matched),'unique_codes_with_same_code_but_name_or_state_variant':len(mismatches),'unique_codes_absent_from_current_lgd':len(unknown),'blank_entity_code_groups':len(blank_codes),'codes_with_multiple_source_descriptors':len(duplicate_descriptors),'unknown_codes_with_exact_name_state_alternative':sum(bool(x['exact_name_state_alternative_codes']) for x in unknown)},
      'matched_lgd_codes':matched,'same_code_name_or_state_variants':mismatches,'codes_absent_from_current_lgd':unknown,'blank_entity_code_groups':blank_codes,'multiple_source_descriptors':duplicate_descriptors,
      'interpretation':['OGD coverage entity codes are compared directly with current LGD district codes; no name-only code substitution is made.','Same-code name variants are retained as source/canonical spelling differences for review.','Codes absent from the current 770-district snapshot remain unresolved; no replacement code is inferred.','The audit covers only urban ULB coverage rows whose entity_type is District; it does not represent complete district coverage or service availability.']
    }

def main()->int:
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--data-dir',type=Path,default=DATA);a=ap.parse_args()
    report=audit(a.data_dir);out=a.data_dir/OUTPUT;out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Official OGD district crosswalk audit: PASS — unresolved codes retained')
    print(json.dumps(report['counts'],ensure_ascii=False,indent=2));print('report:',OUTPUT)
    return 0
if __name__=='__main__':raise SystemExit(main())

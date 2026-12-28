#!/usr/bin/env python3
"""Build a conservative, row-complete owner approval matrix from the 113 service candidates."""
from __future__ import annotations
import argparse, csv, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'docs/MASTER_SPECIFICATION/32_WEBSITE_DISCOVERY_WORKBOOK.md'
OUTPUT = ROOT / 'docs/MASTER_SPECIFICATION/data/SERVICE_PUBLICATION_APPROVAL_MATRIX.csv'
HEADERS = ['catalogue_id','candidate_service','candidate_scope','delivery_model','capability_confirmation','capability_evidence_reference','operating_method_and_scope','safety_compliance_review','safety_compliance_evidence_reference','confirmed_geographic_coverage','service_limitations_and_exclusions','bilingual_public_description_en','bilingual_public_description_hi','owner_service_approval','public_content_approval','owner_approval_reference_date','website_publish_status','review_notes']
def parse_rows(markdown: str) -> list[dict[str,str]]:
    marker = '## 4. Comprehensive pest-control service catalogue'
    if marker not in markdown: raise ValueError('service catalogue section missing')
    section = markdown.split(marker,1)[1].split('\n## 5. Service geography and contact channels',1)[0]
    rows=[]
    for line in section.splitlines():
        if not line.lstrip().startswith('|'): continue
        cells=[c.strip() for c in line.strip().strip('|').split('|')]
        if cells and re.fullmatch(r'WDS-\d{3}',cells[0]):
            if len(cells) != 11: raise ValueError(f'{cells[0]} has {len(cells)} source cells')
            rows.append(dict(zip(['id','name','scope','publication','model','evidence','coverage','compliance','owner','content','publish'],cells)))
    if len(rows)!=113 or {r['id'] for r in rows}!={f'WDS-{i:03d}' for i in range(1,114)}: raise ValueError(f'expected 113 unique WDS rows, found {len(rows)}')
    return rows
def build(source: Path, output: Path) -> int:
    rows=parse_rows(source.read_text(encoding='utf-8'))
    output.parent.mkdir(parents=True,exist_ok=True)
    with output.open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=HEADERS,lineterminator='\n'); writer.writeheader()
        for r in rows:
            writer.writerow({'catalogue_id':r['id'],'candidate_service':r['name'],'candidate_scope':r['scope'],'delivery_model':r['model'],'capability_confirmation':'OWNER INPUT REQUIRED','capability_evidence_reference':r['evidence'],'operating_method_and_scope':'OWNER INPUT REQUIRED','safety_compliance_review':r['compliance'],'safety_compliance_evidence_reference':'NOT PROVIDED','confirmed_geographic_coverage':r['coverage'],'service_limitations_and_exclusions':'OWNER INPUT REQUIRED','bilingual_public_description_en':'NOT DRAFTED — VERIFY CAPABILITY FIRST','bilingual_public_description_hi':'NOT DRAFTED — VERIFY CAPABILITY FIRST','owner_service_approval':r['owner'],'public_content_approval':r['content'],'owner_approval_reference_date':'NOT PROVIDED','website_publish_status':'BLOCKED','review_notes':'Internal candidate only. No public availability claim. Fertilizer/khad-bhandar exclusion remains absolute.'})
    return len(rows)
def main():
    p=argparse.ArgumentParser(); p.add_argument('--source',type=Path,default=SOURCE); p.add_argument('--output',type=Path,default=OUTPUT); a=p.parse_args(); print(f'Service publication matrix: {build(a.source,a.output)}/113 rows -> {a.output}')
if __name__=='__main__': main()

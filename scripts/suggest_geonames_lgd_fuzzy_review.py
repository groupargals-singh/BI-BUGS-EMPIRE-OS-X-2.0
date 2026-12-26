#!/usr/bin/env python3
"""Rank non-authoritative fuzzy GeoNames/LGD district candidates for human review.

No candidate is assigned. State must match exactly after normalization; scores
are triage signals only and cannot establish identity or historical boundaries.
"""
from __future__ import annotations
import argparse,csv,difflib,json,re,unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'docs'/'MASTER_SPECIFICATION'/'data'
GROUPS=DATA/'LOCATION_CROSSWALK_GAP_AUDIT.csv';CANDIDATES=DATA/'LOCATION_CROSSWALK_CANDIDATES.csv';LGD=DATA/'INDIA_LGD_STATES_DISTRICTS.json'
OUTPUT=DATA/'LOCATION_CROSSWALK_FUZZY_REVIEW.csv'
FIELDS=['admin1_name','admin2_code','admin2_name','record_count','candidate_lgd_district_code','candidate_district_name','candidate_state_name','similarity_score','runner_up_district_name','runner_up_score','score_gap','review_priority','review_status']
def normalize(value):
 value=unicodedata.normalize('NFKD',value or '');value=''.join(c for c in value if not unicodedata.combining(c)).casefold();value=re.sub(r'[^a-z0-9]+',' ',value).strip();value=re.sub(r'^(?:district|dist|zilla|zila)\s+','',value);value=re.sub(r'\s+(?:district|dist|zilla|zila)$','',value);return ' '.join(value.split())
def build(groups,districts,exact_candidates):
 by_state={}
 for d in districts:by_state.setdefault(normalize(d.get('state_name','')),[]).append(d)
 exact={(r.get('admin1_name',''),r.get('admin2_code','')):r for r in exact_candidates}
 out=[];counts={'input_groups':len(groups),'exact_unique_candidates_preserved':0,'fuzzy_high_similarity_review':0,'fuzzy_possible_review':0,'weak_or_no_candidate':0}
 for g in groups:
  key=(g.get('admin1_name',''),g.get('admin2_code',''));old=exact.get(key)
  if old and old.get('candidate_status')=='EXACT_NAME_AND_STATE_UNIQUE_CANDIDATE_NOT_ASSIGNED':
   out.append({'admin1_name':g['admin1_name'],'admin2_code':g['admin2_code'],'admin2_name':g['admin2_name'],'record_count':g['record_count'],'candidate_lgd_district_code':old['candidate_lgd_district_code'],'candidate_district_name':old['candidate_district_name'],'candidate_state_name':old['candidate_state_name'],'similarity_score':'1.0000','runner_up_district_name':'','runner_up_score':'','score_gap':'','review_priority':'EXACT_NAME_STATE_REVIEW','review_status':'EXACT_CANDIDATE_NOT_ASSIGNED'})
   counts['exact_unique_candidates_preserved']+=1;continue
  q=normalize(g.get('admin2_name',''));rank=[]
  for d in by_state.get(normalize(g.get('admin1_name','')),[]):
   name=normalize(d.get('district_name',''));score=difflib.SequenceMatcher(None,q,name).ratio()
   rank.append((score,d))
  rank.sort(key=lambda x:(-x[0],str(x[1].get('lgd_district_code',''))))
  best=rank[0] if rank else (0.0,{}) ; second=rank[1] if len(rank)>1 else (0.0,{})
  score,d=best;gap=score-second[0]
  if score>=.88:priority='HIGH_SIMILARITY_REVIEW';status='FUZZY_CANDIDATE_NOT_ASSIGNED';counts['fuzzy_high_similarity_review']+=1
  elif score>=.72:priority='POSSIBLE_SIMILARITY_REVIEW';status='FUZZY_CANDIDATE_NOT_ASSIGNED';counts['fuzzy_possible_review']+=1
  else:priority='LOW_SIMILARITY_OR_NO_MATCH';status='NO_RELIABLE_FUZZY_CANDIDATE';counts['weak_or_no_candidate']+=1
  out.append({'admin1_name':g['admin1_name'],'admin2_code':g['admin2_code'],'admin2_name':g['admin2_name'],'record_count':g['record_count'],'candidate_lgd_district_code':str(d.get('lgd_district_code','')),'candidate_district_name':d.get('district_name',''),'candidate_state_name':d.get('state_name',''),'similarity_score':f'{score:.4f}' if rank else '','runner_up_district_name':second[1].get('district_name','') if len(rank)>1 else '','runner_up_score':f'{second[0]:.4f}' if len(rank)>1 else '','score_gap':f'{gap:.4f}' if rank else '','review_priority':priority,'review_status':status})
 return out,counts
def generate(groups_path=GROUPS,candidates_path=CANDIDATES,lgd_path=LGD,output_path=OUTPUT):
 with groups_path.open(encoding='utf-8',newline='') as f:groups=list(csv.DictReader(f))
 with candidates_path.open(encoding='utf-8',newline='') as f:exact=list(csv.DictReader(f))
 districts=json.loads(lgd_path.read_text(encoding='utf-8'))['districts'];rows,metrics=build(groups,districts,exact)
 output_path.parent.mkdir(parents=True,exist_ok=True)
 with output_path.open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=FIELDS,lineterminator='\n');w.writeheader();w.writerows(rows)
 metrics.update({'report_rows':len(rows),'report_path':str(output_path.relative_to(ROOT)) if output_path.is_relative_to(ROOT) else str(output_path),'assignment_policy':'NO_CANDIDATE_ASSIGNED_OR_SOURCE_RECORD_MODIFIED'})
 return metrics
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--groups',type=Path,default=GROUPS);p.add_argument('--candidates',type=Path,default=CANDIDATES);p.add_argument('--lgd',type=Path,default=LGD);p.add_argument('--output',type=Path,default=OUTPUT);a=p.parse_args();m=generate(a.groups,a.candidates,a.lgd,a.output);print('GeoNames/LGD fuzzy review inventory: PASS — suggestions only');print(json.dumps(m,ensure_ascii=False,indent=2));return 0
if __name__=='__main__':raise SystemExit(main())

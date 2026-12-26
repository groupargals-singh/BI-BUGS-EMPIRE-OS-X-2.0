#!/usr/bin/env python3
"""Build a consolidated, non-authoritative register of unresolved LGD/GeoNames exceptions."""
from __future__ import annotations
import argparse, csv, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"docs/MASTER_SPECIFICATION/data"
OUT="LGD_GEOLOCATION_EXCEPTION_REVIEW_REGISTER_2026-12-26.csv"
FIELDS=["issue_id","category","source_key","state_or_admin1","source_values","related_count","review_priority","review_status","required_evidence","disposition"]
def build(data_dir:Path=DATA,output_path:Path|None=None):
 urban=json.loads((data_dir/"LGD_OGD_URBAN_ULB_RECONCILIATION_2026-12-26.json").read_text())
 district=json.loads((data_dir/"LGD_OGD_DISTRICT_CROSSWALK_AUDIT_2026-12-26.json").read_text())
 fuzzy_path=data_dir/"LOCATION_CROSSWALK_FUZZY_REVIEW.csv"; rows=[]
 def add(cat,key,state,values,count,priority,evidence):
  rows.append({"issue_id":f"LOC-EX-{len(rows)+1:04d}","category":cat,"source_key":str(key),"state_or_admin1":state,"source_values":values,"related_count":count,"review_priority":priority,"review_status":"UNRESOLVED_REVIEW_ONLY","required_evidence":evidence,"disposition":"NO AUTOMATIC CODE OR NAME CHANGE"})
 for x in urban.get("multi_type_codes",[]): add("OGD_ULB_TYPE_VARIANT",x["local_body_code"],""," | ".join(x["type_variants"]),"","HIGH","Current LGD record or authoritative State/ULB notification establishing current classification.")
 for x in urban.get("multi_name_codes",[]): add("OGD_ULB_NAME_VARIANT",x["local_body_code"],""," | ".join(x["name_variants"]),"","HIGH","Current official LGD/ULB spelling or notification; retain valid aliases separately.")
 for category,key in [("ARCHIVE_ONLY_ULB_CODE","archive_only_codes"),("OGD_ONLY_ULB_CODE","ogd_only_codes")]:
  for code in urban.get(key,[]): add(category,code,"","","","MEDIUM","Compare dated official LGD snapshots or official change/cancellation record; snapshot difference alone is not proof.")
 for code in urban.get("matched_code_name_difference_codes",[]): add("MATCHED_ULB_NAME_DIFF",code,"","2026-12-08 archive vs 2026-12-26 OGD","","MEDIUM","Verify current official spelling and historical name from dated LGD source; preserve aliases.")
 for x in district.get("codes_absent_from_current_lgd",[]):
  desc="; ".join(f"{s} / {n}" for s,n in x.get("source_descriptors",[]))
  add("OGD_DISTRICT_CODE_ABSENT",x["entity_code"],"",desc,x.get("row_count",""),"HIGH","Official LGD district-code history and State government reorganisation notification.")
 for x in district.get("same_code_name_or_state_variants",[]):
  desc="; ".join(f"{s} / {n}" for s,n in x.get("source_descriptors",[]))
  add("OGD_DISTRICT_SAME_CODE_VARIANT",x["entity_code"],x.get("lgd_state_name",""),desc,x.get("row_count",""),"HIGH","Confirm same-code name/State history using official LGD and State gazette/notification.")
 if fuzzy_path.exists():
  with fuzzy_path.open(encoding="utf-8",newline="") as f:
   for x in csv.DictReader(f): add("GEONAMES_ADMIN2_CROSSWALK",x.get("admin2_code",""),x.get("admin1_name",""),x.get("admin2_name",""),x.get("record_count",""),x.get("review_priority","LOW"),"Independent official district crosswalk; fuzzy similarity and GeoNames admin2 codes are not LGD identity evidence.")
 output_path=output_path or data_dir/OUT; output_path.parent.mkdir(parents=True,exist_ok=True)
 with output_path.open("w",encoding="utf-8",newline="") as f:
  w=csv.DictWriter(f,fieldnames=FIELDS,lineterminator="\n"); w.writeheader(); w.writerows(rows)
 counts={}
 for r in rows: counts[r["category"]]=counts.get(r["category"],0)+1
 expected={"OGD_ULB_TYPE_VARIANT":len(urban.get("multi_type_codes",[])),"OGD_ULB_NAME_VARIANT":len(urban.get("multi_name_codes",[])),"ARCHIVE_ONLY_ULB_CODE":len(urban.get("archive_only_codes",[])),"OGD_ONLY_ULB_CODE":len(urban.get("ogd_only_codes",[])),"MATCHED_ULB_NAME_DIFF":len(urban.get("matched_code_name_difference_codes",[])),"OGD_DISTRICT_CODE_ABSENT":len(district.get("codes_absent_from_current_lgd",[])),"OGD_DISTRICT_SAME_CODE_VARIANT":len(district.get("same_code_name_or_state_variants",[]))}
 if fuzzy_path.exists():
  with fuzzy_path.open(encoding="utf-8",newline="") as f: expected["GEONAMES_ADMIN2_CROSSWALK"]=sum(1 for _ in csv.DictReader(f))
 if counts!=expected: raise ValueError(f"Review register category counts differ: {counts} != {expected}")
 if any(r["review_status"]!="UNRESOLVED_REVIEW_ONLY" or r["disposition"]!="NO AUTOMATIC CODE OR NAME CHANGE" for r in rows): raise ValueError("Unsafe disposition found")
 return {"rows":len(rows),"counts":counts,"output":str(output_path),"automatic_assignments":0}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("--data-dir",type=Path,default=DATA);p.add_argument("--output",type=Path);a=p.parse_args();print(json.dumps(build(a.data_dir,a.output),indent=2));return 0
if __name__=="__main__": raise SystemExit(main())

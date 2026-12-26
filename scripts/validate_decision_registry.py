#!/usr/bin/env python3
"""Validate that the Decision Registry matches every canonical BI-BUGS decision."""
from __future__ import annotations
import argparse,re,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
LOG=ROOT/"docs/DECISIONS/DECISION_LOG.md"
REGISTRY=ROOT/"docs/MASTER_SPECIFICATION/25_DECISION_REGISTRY.md"
ID_RE=re.compile(r"^## (DEC-BBE-\d{3}) — ",re.M)
TABLE_RE=re.compile(r"^\| (DEC-BBE-\d{3}) \|",re.M)
REQUIRED=["- **Status:**","- **Date:**","- **Owner / approver:**","- **Context and constraints:**","- **Options considered:**","- **Evidence, assumptions, and uncertainty:**","- **Decision and rationale:**","- **Consequences, risks, and alternatives rejected:**","- **Related requirements, features, modules, commits, and tests:**","- **Reversal conditions / review date:"]
def validate(log_path:Path=LOG,registry_path:Path=REGISTRY):
 log=log_path.read_text(encoding="utf-8");registry=registry_path.read_text(encoding="utf-8")
 log_ids=ID_RE.findall(log);registry_ids=TABLE_RE.findall(registry)
 errors=[]
 for label,ids in [("decision log",log_ids),("decision registry",registry_ids)]:
  dup=sorted({x for x in ids if ids.count(x)>1})
  if dup:errors.append(f"duplicate IDs in {label}: {dup}")
 if set(log_ids)!=set(registry_ids):
  errors.append(f"ID mismatch: log-only={sorted(set(log_ids)-set(registry_ids))}; registry-only={sorted(set(registry_ids)-set(log_ids))}")
 blocks=re.split(r"(?=^## DEC-BBE-\d{3} — )",log,flags=re.M)
 for block in blocks:
  m=ID_RE.search(block)
  if not m:continue
  missing=[field for field in REQUIRED if field not in block]
  if missing:errors.append(f"{m.group(1)} missing decision fields: {missing}")
 if errors:raise ValueError("; ".join(errors))
 return {"status":"PASS","decision_count":len(log_ids),"registry_count":len(registry_ids),"ids":log_ids}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("--log",type=Path,default=LOG);p.add_argument("--registry",type=Path,default=REGISTRY);a=p.parse_args()
 try:r=validate(a.log,a.registry)
 except (OSError,ValueError) as e:print("Decision registry validation: FAIL");print(e);return 1
 print("Decision registry validation: PASS");print(json.dumps(r,ensure_ascii=False,indent=2));return 0
if __name__=="__main__":raise SystemExit(main())

import tempfile,unittest
from pathlib import Path
from scripts.validate_decision_registry import validate
FIELDS=["- **Status:** ACCEPTED","- **Date:** 2026-12-26","- **Owner / approver:** Project Owner","- **Context and constraints:** Context","- **Options considered:** Options","- **Evidence, assumptions, and uncertainty:** Evidence","- **Decision and rationale:** Decision","- **Consequences, risks, and alternatives rejected:** Consequences","- **Related requirements, features, modules, commits, and tests:** Related","- **Reversal conditions / review date:** Review"]
class DecisionRegistryTests(unittest.TestCase):
 def write(self,d,log_ids,reg_ids,fields=True):
  log=d/"log.md";reg=d/"registry.md"
  blocks=[]
  for x in log_ids:blocks.append("## "+x+" — Sample\n\n"+"\n".join(FIELDS if fields else FIELDS[:-1]))
  log.write_text("\n\n".join(blocks))
  reg.write_text("| Decision ID | Title | Status | Evidence location | Scope boundary |\n|---|---|---|---|---|\n"+"\n".join(f"| {x} | Sample | ACCEPTED | log | Narrow |" for x in reg_ids))
  return log,reg
 def test_matching_registry_and_log_pass(self):
  with tempfile.TemporaryDirectory() as td:
   d=Path(td);a,b=self.write(d,["DEC-BBE-001","DEC-BBE-002"],["DEC-BBE-001","DEC-BBE-002"])
   self.assertEqual(validate(a,b)["decision_count"],2)
 def test_missing_registry_entry_fails(self):
  with tempfile.TemporaryDirectory() as td:
   d=Path(td);a,b=self.write(d,["DEC-BBE-001","DEC-BBE-002"],["DEC-BBE-001"])
   with self.assertRaises(ValueError):validate(a,b)
 def test_duplicate_registry_id_fails(self):
  with tempfile.TemporaryDirectory() as td:
   d=Path(td);a,b=self.write(d,["DEC-BBE-001"],["DEC-BBE-001","DEC-BBE-001"])
   with self.assertRaises(ValueError):validate(a,b)
 def test_missing_required_decision_field_fails(self):
  with tempfile.TemporaryDirectory() as td:
   d=Path(td);a,b=self.write(d,["DEC-BBE-001"],["DEC-BBE-001"],False)
   with self.assertRaises(ValueError):validate(a,b)
if __name__=="__main__":unittest.main()

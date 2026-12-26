import tempfile
import unittest
from pathlib import Path

from scripts.validate_website_requirement_traceability import validate

REQ = """# Requirements
## 1. Confirmed facts
| ID | Fact | Evidence |
|---|---|---|
| WREQ-C-001 | Fact | Source |
| WREQ-C-002 | Fact | Source |
| WREQ-C-003 | Fact | Source |
| WREQ-C-004 | Fact | Source |

## 2. Geographic selector
**Requirement ID:** `WREQ-GEO-001`
**Approval:** `OWNER_APPROVED`
**Acceptance criteria:** Observable.
**Dependencies:** OI-03.
**Lifecycle:** `OWNER_APPROVED`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
"""

def requirement(rid, status, decision="DEC-BBE-007"):
    return f"""## 3. Requirement
**Requirement ID:** `{rid}`
**Approval:** `{status}`
**Source:** {decision}
**Acceptance criteria:** Observable.
**Dependencies:** OI-05.
**Lifecycle:** `{status}`; `NOT IMPLEMENTED`, `NOT TESTED`, `NOT RELEASED`.
"""

WB = """# Workbook
| Register ID | Group | Answer | Conversion | Current status |
|---|---|---|---|---|
""" + "\n".join(
    f"| OI-{n:02d} | Group | Pending | WREQ | " +
    ("PARTIALLY RESOLVED" if n <= 4 else "OPEN") + " |"
    for n in range(1, 12)
) + "\n\nOI-00 — OWNER APPROVED — NEW_WEBSITE_BUILD\n"

LOG = "\n".join(f"## DEC-BBE-{n:03d} — Decision" for n in range(1, 8))
REG = "| Decision ID | Title |\n|---|---|\n" + "\n".join(
    f"| DEC-BBE-{n:03d} | Decision |" for n in range(1, 8)
)


class WebsiteRequirementTraceabilityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.paths = [self.root / name for name in ("requirements.md", "workbook.md", "decisions.md", "registry.md")]
        self.write(REQ, WB, LOG, REG)

    def tearDown(self):
        self.temp.cleanup()

    def write(self, req, wb, log=LOG, reg=REG):
        for path, content in zip(self.paths, (req, wb, log, reg)):
            path.write_text(content, encoding="utf-8")

    def run_validator(self):
        return validate(*self.paths)

    def test_valid_baseline_passes(self):
        self.write(REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") +
                   requirement("WREQ-CJ-003", "PROPOSED"), WB)
        self.assertEqual(self.run_validator()["status"], "PASS")

    def test_missing_owner_input_fails(self):
        self.write(REQ, WB.replace("| OI-11 |", "| OI-10 |", 1))
        with self.assertRaisesRegex(ValueError, "owner-input register"):
            self.run_validator()

    def test_duplicate_requirement_fails(self):
        self.write(REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") * 2 +
                   requirement("WREQ-CJ-003", "PROPOSED"), WB)
        with self.assertRaisesRegex(ValueError, "duplicate detailed"):
            self.run_validator()

    def test_proposed_requirement_cannot_be_approved(self):
        self.write(REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED") +
                   requirement("WREQ-CJ-003", "OWNER_APPROVED"), WB)
        with self.assertRaisesRegex(ValueError, "must remain proposed"):
            self.run_validator()

    def test_missing_decision_reference_fails(self):
        self.write(REQ + requirement("WREQ-CJ-002", "OWNER_APPROVED", "DEC-BBE-999") +
                   requirement("WREQ-CJ-003", "PROPOSED"), WB)
        with self.assertRaisesRegex(ValueError, "missing decisions"):
            self.run_validator()


if __name__ == "__main__":
    unittest.main()

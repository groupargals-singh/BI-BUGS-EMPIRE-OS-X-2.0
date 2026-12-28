from __future__ import annotations

import csv
import gzip
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs" / "MASTER_SPECIFICATION" / "data"


class OfficialOgdCrosswalkReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reference = json.loads((DATA / "LGD_OGD_DISTRICTS_CROSSWALK_REFERENCE_2026-12-28.json").read_text(encoding="utf-8"))
        with (DATA / "LOCATION_CROSSWALK_CANDIDATES_OGD_2026-12-28.csv").open(encoding="utf-8", newline="") as handle:
            cls.candidates = list(csv.DictReader(handle))
        with (DATA / "LOCATION_CROSSWALK_FUZZY_REVIEW_OGD_2026-12-28.csv").open(encoding="utf-8", newline="") as handle:
            cls.fuzzy = list(csv.DictReader(handle))

    def test_reference_is_pinned_to_official_ogd_snapshot(self):
        self.assertEqual(self.reference["source_updated_date"], "2026-12-28T03:00:23Z")
        self.assertEqual(self.reference["source_sha256"], "bbbde508d660a15a17cc2387fa8d0d956856555c02d595c5b464ba52698666f6")
        self.assertEqual(self.reference["district_rows"], 785)
        self.assertEqual(self.reference["unique_district_codes"], 785)
        self.assertEqual(self.reference["state_count"], 36)
        self.assertEqual(len(self.reference["districts"]), 785)

    def test_all_265_unmatched_geonames_admin2_groups_are_retained(self):
        self.assertEqual(len(self.candidates), 265)
        self.assertEqual(len(self.fuzzy), 265)
        keys = {(r["admin1_name"], r["admin2_code"]) for r in self.candidates}
        fuzzy_keys = {(r["admin1_name"], r["admin2_code"]) for r in self.fuzzy}
        self.assertEqual(keys, fuzzy_keys)
        self.assertEqual(len(keys), 265)

    def test_exact_candidates_are_unique_and_remain_unassigned(self):
        exact = [r for r in self.candidates if r["candidate_status"] == "EXACT_NAME_AND_STATE_UNIQUE_CANDIDATE_NOT_ASSIGNED"]
        missing = [r for r in self.candidates if r["candidate_status"] == "NO_EXACT_NAME_AND_STATE_CANDIDATE"]
        ambiguous = [r for r in self.candidates if r["candidate_status"] == "AMBIGUOUS_EXACT_NAME_AND_STATE_REVIEW_REQUIRED"]
        self.assertEqual((len(exact), len(missing), len(ambiguous)), (78, 187, 0))
        self.assertTrue(all(r["candidate_lgd_district_code"] for r in exact))
        self.assertTrue(all(r["candidate_status"].endswith("NOT_ASSIGNED") for r in exact))
        self.assertTrue(all(not r["candidate_lgd_district_code"] for r in missing))

    def test_fuzzy_triage_remains_review_only(self):
        from collections import Counter
        counts = Counter(r["review_status"] for r in self.fuzzy)
        self.assertEqual(counts["EXACT_CANDIDATE_NOT_ASSIGNED"], 78)
        self.assertEqual(counts["FUZZY_CANDIDATE_NOT_ASSIGNED"], 65)
        self.assertEqual(counts["NO_RELIABLE_FUZZY_CANDIDATE"], 122)
        self.assertTrue(all(r["review_status"] != "ASSIGNED" for r in self.fuzzy))

    def test_geonames_source_rows_are_not_modified_or_assigned(self):
        source = DATA / "INDIA_POPULATED_PLACES.tsv.gz"
        total = unmatched = 0
        with gzip.open(source, "rt", encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle, delimiter="\t"):
                total += 1
                if not row.get("lgd_district_code"):
                    unmatched += 1
        self.assertEqual(total, 549031)
        self.assertEqual(unmatched, 119416)

    def test_versioned_review_files_do_not_overwrite_historical_candidates(self):
        self.assertTrue((DATA / "LOCATION_CROSSWALK_CANDIDATES.csv").exists())
        self.assertTrue((DATA / "LOCATION_CROSSWALK_FUZZY_REVIEW.csv").exists())
        self.assertNotEqual(
            (DATA / "LOCATION_CROSSWALK_CANDIDATES.csv").read_bytes(),
            (DATA / "LOCATION_CROSSWALK_CANDIDATES_OGD_2026-12-28.csv").read_bytes(),
        )


if __name__ == "__main__":
    unittest.main()

import unittest

from scripts.suggest_geonames_lgd_crosswalk_candidates import (
    build_candidates,
    normalize_name,
)


class GeoNamesLgdCandidateTests(unittest.TestCase):
    def test_normalizes_accents_and_generic_district_prefix(self):
        self.assertEqual(normalize_name("Pashchim Singhbhūm District"), "pashchim singhbhum")
        self.assertEqual(normalize_name("Shājahānpur"), "shajahanpur")

    def test_unique_exact_state_and_district_is_candidate_not_assignment(self):
        groups = [{
            "admin1_name": "Uttar Pradesh",
            "admin2_code": "158",
            "admin2_name": "District Raebareli",
            "record_count": "5374",
        }]
        districts = [{
            "lgd_district_code": 123,
            "district_name": "Raebareli",
            "state_name": "Uttar Pradesh",
        }]
        rows, metrics = build_candidates(groups, districts)
        self.assertEqual(rows[0]["candidate_lgd_district_code"], 123)
        self.assertEqual(
            rows[0]["candidate_status"],
            "EXACT_NAME_AND_STATE_UNIQUE_CANDIDATE_NOT_ASSIGNED",
        )
        self.assertEqual(metrics["unique_exact_name_state_candidates"], 1)
        self.assertNotIn("assigned_lgd_district_code", rows[0])

    def test_same_name_in_different_state_is_not_candidate(self):
        groups = [{
            "admin1_name": "Uttar Pradesh",
            "admin2_code": "1",
            "admin2_name": "Example",
            "record_count": "10",
        }]
        districts = [{
            "lgd_district_code": 456,
            "district_name": "Example",
            "state_name": "Rajasthan",
        }]
        rows, metrics = build_candidates(groups, districts)
        self.assertEqual(rows[0]["candidate_lgd_district_code"], "")
        self.assertEqual(rows[0]["candidate_status"], "NO_EXACT_NAME_AND_STATE_CANDIDATE")
        self.assertEqual(metrics["no_exact_name_state_candidate"], 1)

    def test_duplicate_exact_name_and_state_is_ambiguous(self):
        groups = [{
            "admin1_name": "Example State",
            "admin2_code": "1",
            "admin2_name": "Example",
            "record_count": "10",
        }]
        districts = [
            {"lgd_district_code": 1, "district_name": "Example", "state_name": "Example State"},
            {"lgd_district_code": 2, "district_name": "Example", "state_name": "Example State"},
        ]
        rows, metrics = build_candidates(groups, districts)
        self.assertEqual(rows[0]["candidate_lgd_district_code"], "")
        self.assertEqual(rows[0]["candidate_status"], "AMBIGUOUS_EXACT_NAME_AND_STATE_REVIEW_REQUIRED")
        self.assertEqual(metrics["ambiguous_exact_name_state_candidates"], 1)


if __name__ == "__main__":
    unittest.main()

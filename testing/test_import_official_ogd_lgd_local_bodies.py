import csv
import gzip
import json
import tempfile
import unittest
from pathlib import Path

from scripts.import_official_ogd_lgd_local_bodies import download_snapshot


class OfficialOgdLgdImportTests(unittest.TestCase):
    def test_requires_api_key_and_does_not_create_snapshot(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "data.csv.gz"
            with self.assertRaisesRegex(ValueError, "DATA_GOV_IN_API_KEY"):
                download_snapshot("", output)
            self.assertFalse(output.exists())

    def test_rejects_page_limit_above_api_maximum(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaisesRegex(ValueError, "between 1 and 10000"):
                download_snapshot("test-key", Path(temp) / "data.csv.gz", page_limit=10001)
    
    def test_paginates_all_rows_and_writes_snapshot_and_manifest(self):
        pages = {
            0: {
                "total": "3",
                "updated_date": "2026-12-25T06:05:37Z",
                "field": [{"id": "stateCode"}, {"id": "localBodyCode"}],
                "records": [
                    {"stateCode": 1, "localBodyCode": 101},
                    {"stateCode": 1, "localBodyCode": 102},
                ],
            },
            2: {
                "total": "3",
                "updated_date": "2026-12-25T06:05:37Z",
                "records": [{"stateCode": 2, "localBodyCode": 201}],
            },
        }

        def fetch(offset, limit):
            self.assertEqual(limit, 2)
            return pages[offset]

        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "data.csv.gz"
            manifest = Path(temp) / "manifest.json"
            result = download_snapshot(
                "test-key", output, manifest, fetch_page=fetch,
                page_limit=2, sleep=lambda _: None, progress=lambda _: None,
            )
            with gzip.open(output, "rt", encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), 3)
            self.assertEqual(rows[2]["localBodyCode"], "201")
            self.assertEqual(result["source_total_records"], 3)
            self.assertEqual(result["imported_rows"], 3)
            self.assertEqual(result["page_count"], 2)
            saved = json.loads(manifest.read_text(encoding="utf-8"))
            self.assertNotIn("test-key", manifest.read_text(encoding="utf-8"))
            self.assertEqual(saved["api_key_storage"], "NOT STORED; supplied via DATA_GOV_IN_API_KEY environment variable")
            self.assertFalse(output.with_name(output.name + ".part").exists())

    def test_rejects_total_change_and_discards_partial_snapshot(self):
        pages = {
            0: {"total": "3", "updated_date": "d", "field": [{"id": "x"}], "records": [{"x": 1}, {"x": 2}]},
            2: {"total": "4", "updated_date": "d", "records": [{"x": 3}]},
        }
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "data.csv.gz"
            with self.assertRaisesRegex(ValueError, "total changed"):
                download_snapshot(
                    "test-key", output, Path(temp) / "manifest.json",
                    fetch_page=lambda offset, limit: pages[offset],
                    page_limit=2, sleep=lambda _: None, progress=lambda _: None,
                )
            self.assertFalse(output.exists())
            self.assertFalse(output.with_name(output.name + ".part").exists())

    def test_rejects_empty_page_before_total(self):
        pages = {
            0: {"total": "3", "updated_date": "d", "field": [{"id": "x"}], "records": [{"x": 1}, {"x": 2}]},
            2: {"total": "3", "updated_date": "d", "records": []},
        }
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaisesRegex(ValueError, "no records"):
                download_snapshot(
                    "test-key", Path(temp) / "data.csv.gz", Path(temp) / "manifest.json",
                    fetch_page=lambda offset, limit: pages[offset],
                    page_limit=2, sleep=lambda _: None, progress=lambda _: None,
                )


if __name__ == "__main__":
    unittest.main()

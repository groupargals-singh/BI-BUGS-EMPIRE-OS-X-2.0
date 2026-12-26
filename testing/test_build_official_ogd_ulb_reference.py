import csv
import gzip
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from scripts.build_official_ogd_ulb_reference import build


def write_source(path, rows):
    with path.open("wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
            import io
            stream = io.TextIOWrapper(gz, encoding="utf-8", newline="")
            fields = list(rows[0])
            writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
            writer.writeheader(); writer.writerows(rows); stream.flush(); stream.detach()
    h = hashlib.sha256(path.read_bytes()).hexdigest()
    return h


class OfficialOgdUrbanUlbBuildTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.data = Path(self.temp.name)
        self.rows = [
            {"stateCode":"1", "stateNameEnglish":"State A", "localBodyCode":"10", "localBodyNameEnglish":"Town A", "localBodyNameLocal":"A", "localBodyTypeCode":"7", "localBodyTypeName":"Municipality", "entityCode":"100", "entityName":"Village X", "entityType":"Village", "coverageType":"PART", "date_updated":"2026-12-26"},
            {"stateCode":"1", "stateNameEnglish":"State A", "localBodyCode":"10", "localBodyNameEnglish":"Town A", "localBodyNameLocal":"A", "localBodyTypeCode":"7", "localBodyTypeName":"Municipality", "entityCode":"101", "entityName":"Village Y", "entityType":"Village", "coverageType":"PART", "date_updated":"2026-12-26"},
            {"stateCode":"1", "stateNameEnglish":"State A", "localBodyCode":"11", "localBodyNameEnglish":"Town B", "localBodyNameLocal":"B", "localBodyTypeCode":"5", "localBodyTypeName":"Town Panchayat", "entityCode":"102", "entityName":"Village Z", "entityType":"Village", "coverageType":"PART", "date_updated":"2026-12-26"},
            {"stateCode":"1", "stateNameEnglish":"State A", "localBodyCode":"11", "localBodyNameEnglish":"Town B", "localBodyNameLocal":"B", "localBodyTypeCode":"7", "localBodyTypeName":"Municipality", "entityCode":"103", "entityName":"Village W", "entityType":"Village", "coverageType":"PART", "date_updated":"2026-12-26"},
            {"stateCode":"1", "stateNameEnglish":"State A", "localBodyCode":"12", "localBodyNameEnglish":"Village C", "localBodyNameLocal":"C", "localBodyTypeCode":"4", "localBodyTypeName":"Village Panchayat", "entityCode":"104", "entityName":"Village C", "entityType":"Village", "coverageType":"PART", "date_updated":"2026-12-26"},
        ]
        source = self.data / "LGD_OGD_LOCAL_BODIES_API.csv.gz"
        sha = write_source(source, self.rows)
        manifest = {"resource_uuid":"uuid", "source_updated_date":"2026-12-26", "imported_rows":5, "output_sha256":sha}
        (self.data / "LGD_OGD_LOCAL_BODIES_API_MANIFEST.json").write_text(json.dumps(manifest), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_filters_rural_types_and_deduplicates_master_codes(self):
        audit = build(self.data)
        self.assertEqual(audit["counts"]["urban_coverage_rows"], 4)
        self.assertEqual(audit["counts"]["unique_urban_local_body_codes"], 2)
        with gzip.open(self.data / "LGD_OGD_URBAN_LOCAL_BODIES_2026-12-26.csv.gz", "rt", encoding="utf-8", newline="") as f:
            master = list(csv.DictReader(f))
        self.assertEqual([r["local_body_code"] for r in master], ["10", "11"])

    def test_flags_type_and_name_variants_without_guessing(self):
        audit = build(self.data)
        self.assertEqual(audit["counts"]["codes_with_multiple_type_labels"], 1)
        with gzip.open(self.data / "LGD_OGD_URBAN_LOCAL_BODIES_2026-12-26.csv.gz", "rt", encoding="utf-8", newline="") as f:
            rows = {r["local_body_code"]:r for r in csv.DictReader(f)}
        self.assertEqual(rows["11"]["review_status"], "REVIEW_REQUIRED")
        self.assertIn("Municipality", rows["11"]["local_body_type_names"])
        self.assertIn("Town Panchayat", rows["11"]["local_body_type_names"])

    def test_preserves_all_urban_coverage_associations(self):
        build(self.data)
        with gzip.open(self.data / "LGD_OGD_URBAN_LOCAL_BODY_COVERAGE_2026-12-26.csv.gz", "rt", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 4)
        self.assertEqual({r["entity_code"] for r in rows}, {"100", "101", "102", "103"})

    def test_rejects_source_checksum_mismatch(self):
        manifest_path = self.data / "LGD_OGD_LOCAL_BODIES_API_MANIFEST.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["output_sha256"] = "0" * 64
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            build(self.data)


if __name__ == "__main__":
    unittest.main()

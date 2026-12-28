import csv, tempfile, unittest
from pathlib import Path
from scripts.build_service_publication_matrix import SOURCE, build, parse_rows, HEADERS
class ServicePublicationMatrixTests(unittest.TestCase):
    def test_source_has_113_unique_candidates(self):
        rows=parse_rows(SOURCE.read_text(encoding='utf-8'))
        self.assertEqual(len(rows),113)
        self.assertEqual(rows[0]['id'],'WDS-001'); self.assertEqual(rows[-1]['id'],'WDS-113')
    def test_generated_matrix_has_all_required_review_fields_and_blocks_every_row(self):
        with tempfile.TemporaryDirectory() as td:
            out=Path(td)/'matrix.csv'; self.assertEqual(build(SOURCE,out),113)
            with out.open(encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
            self.assertEqual(len(rows),113); self.assertEqual(list(rows[0]),HEADERS)
            self.assertTrue(all(r['website_publish_status']=='BLOCKED' for r in rows))
            self.assertTrue(all(r['capability_confirmation']=='OWNER INPUT REQUIRED' for r in rows))
            self.assertTrue(all(r['bilingual_public_description_en'].startswith('NOT DRAFTED') for r in rows))
            self.assertEqual(rows[-1]['catalogue_id'],'WDS-113')
    def test_duplicate_or_missing_source_row_rejected(self):
        source=SOURCE.read_text(encoding='utf-8')
        with self.assertRaises(ValueError): parse_rows(source.replace('| WDS-113 |','| WDS-112 |',1))
if __name__=='__main__': unittest.main()

class ServicePublicationBlueprintTests(unittest.TestCase):
    def test_committed_matrix_matches_reproducible_generator(self):
        from scripts.build_service_publication_matrix import OUTPUT
        with tempfile.TemporaryDirectory() as td:
            generated=Path(td)/'matrix.csv'; build(SOURCE,generated)
            self.assertEqual(generated.read_bytes(),OUTPUT.read_bytes())
    def test_blueprint_covers_all_four_experiences_and_safe_fallbacks(self):
        blueprint=(SOURCE.parent/'38_RELEASE1_UI_UX_BLUEPRINT.md').read_text(encoding='utf-8')
        for phrase in ('Services experience template','Contact/enquiry experience template','Business Address experience template','Previous Work experience template','low-power','prefers-reduced-motion','LCP ≤ 2.5 s','SERVICE_PUBLICATION_APPROVAL_MATRIX.csv'):
            self.assertIn(phrase,blueprint)
        self.assertIn('No automatic publication from the 113-row candidate inventory',blueprint)

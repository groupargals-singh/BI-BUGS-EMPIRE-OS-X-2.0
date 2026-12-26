import tempfile
import unittest
from pathlib import Path

from scripts.validate_markdown_integrity import validate


class MarkdownIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "docs").mkdir()

    def tearDown(self):
        self.temp.cleanup()

    def test_valid_relative_and_external_links_pass(self):
        (self.root / "docs" / "target.md").write_text("# Target\n", encoding="utf-8")
        (self.root / "docs" / "index.md").write_text(
            "[local](target.md) [external](https://example.com)\n", encoding="utf-8"
        )
        result = validate(self.root)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["local_links"], 1)

    def test_missing_relative_link_fails(self):
        (self.root / "docs" / "index.md").write_text("[missing](absent.md)\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "broken local link"):
            validate(self.root)

    def test_image_link_is_checked(self):
        (self.root / "docs" / "index.md").write_text("![image](missing.png)\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "broken local link"):
            validate(self.root)

    def test_unclosed_fence_fails(self):
        (self.root / "docs" / "index.md").write_text("```python\nprint(1)\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "unclosed"):
            validate(self.root)

    def test_balanced_tilde_fence_passes(self):
        (self.root / "docs" / "index.md").write_text("~~~text\nbody\n~~~\n", encoding="utf-8")
        self.assertEqual(validate(self.root)["status"], "PASS")


if __name__ == "__main__":
    unittest.main()

import unittest
from pathlib import Path

from scripts.evidence_indexer import index_repository
from scripts.repository_inventory import inventory


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"


class Phase6Tests(unittest.TestCase):
    def test_fixtures_are_explicitly_synthetic(self):
        readme = (FIXTURES / "README.md").read_text(encoding="utf-8")
        self.assertIn("fictional", readme.lower())
        self.assertIn("synthetic", readme.lower())

    def test_ai_ml_fixture_has_real_evidence_candidates(self):
        findings = index_repository(FIXTURES / "ai-ml-project")
        names = {item["source_file"] for item in findings}
        self.assertTrue(any("model" in name for name in names))
        self.assertTrue(any("train" in name for name in names))
        self.assertTrue(any("evaluate" in name for name in names))
        self.assertTrue(all(not item["verified"] for item in findings))

    def test_software_fixture_inventory_does_not_require_ml_sections(self):
        report = inventory(FIXTURES / "software-project")
        paths = {item["path"] for item in report["files"]}
        self.assertIn("frontend/app.js", paths)
        self.assertIn("backend/routes.py", paths)
        self.assertIn("database/schema.sql", paths)
        text = "\n".join((FIXTURES / "software-project" / path).read_text(encoding="utf-8") for path in paths)
        self.assertNotIn("training", text.lower())

    def test_incomplete_fixture_identifies_missing_evidence(self):
        findings = index_repository(FIXTURES / "incomplete-project")
        self.assertEqual([], findings)
        report = inventory(FIXTURES / "incomplete-project")
        self.assertLess(report["file_count"], 5)

    def test_double_blind_template_contains_no_assumed_author(self):
        author_template = (ROOT / "templates" / "author-information.md").read_text(encoding="utf-8")
        latex = (ROOT / "templates" / "latex" / "main.tex").read_text(encoding="utf-8")
        self.assertIn("double-blind", author_template)
        self.assertIn("remove author names and affiliations", latex.lower())

    def test_synthetic_log_is_not_copied_as_verified_real_result(self):
        log = (FIXTURES / "ai-ml-project" / "results" / "synthetic-results.log").read_text(encoding="utf-8")
        self.assertIn("accuracy=0.75", log)
        self.assertIn("synthetic", log.lower())


if __name__ == "__main__":
    unittest.main()

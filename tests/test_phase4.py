import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class Phase4Tests(unittest.TestCase):
    def test_detailed_reference_files_exist(self):
        required = {
            "ieee-conference-guidelines.md",
            "ieee-paper-structure.md",
            "ieee-writing-style.md",
            "research-methodology.md",
            "citation-and-referencing.md",
            "technical-evidence-rules.md",
            "project-analysis-guide.md",
            "experiment-reporting.md",
            "figures-and-tables.md",
            "plagiarism-and-research-integrity.md",
            "quality-checklist.md",
        }
        actual = {path.name for path in (ROOT / "references").glob("*.md")}
        self.assertEqual(required, actual)

    def test_latex_template_is_not_an_invented_example_paper(self):
        tex = (ROOT / "templates" / "latex" / "main.tex").read_text(encoding="utf-8")
        bib = (ROOT / "templates" / "latex" / "references.bib").read_text(encoding="utf-8")
        self.assertIn("IEEEtran", tex)
        self.assertIn("<PROJECT TITLE>", tex)
        self.assertIn("Evidence-backed abstract text", tex)
        self.assertNotIn("@article", bib.lower())


if __name__ == "__main__":
    unittest.main()

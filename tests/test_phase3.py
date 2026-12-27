import json
import tempfile
import unittest
from pathlib import Path

from scripts.citation_validator import validate as validate_citations
from scripts.evidence_indexer import index_repository
from scripts.latex_validator import validate as validate_latex
from scripts.repository_inventory import inventory


ROOT = Path(__file__).resolve().parents[1]


class Phase3Tests(unittest.TestCase):
    def test_json_schemas_are_valid_json(self):
        for path in (ROOT / "schemas").glob("*.json"):
            with self.subTest(path=path.name):
                json.loads(path.read_text(encoding="utf-8"))

    def test_repository_inventory_excludes_dependency_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "src").mkdir()
            (root / "node_modules").mkdir()
            (root / "src" / "main.py").write_text("print('ok')\n", encoding="utf-8")
            (root / "node_modules" / "package.js").write_text("x\n", encoding="utf-8")
            report = inventory(root)
            paths = {item["path"] for item in report["files"]}
            self.assertIn("src/main.py", paths)
            self.assertNotIn("node_modules/package.js", paths)

    def test_evidence_indexer_does_not_mark_candidates_verified(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "train_model.py").write_text("pass\n", encoding="utf-8")
            findings = index_repository(root)
            self.assertTrue(findings)
            self.assertFalse(findings[0]["verified"])

    def test_citation_validator_detects_missing_entry(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            bib = root / "references.bib"
            tex = root / "paper.tex"
            bib.write_text("@article{known, title={Known}, author={A. Author}, year={2024}}\n", encoding="utf-8")
            tex.write_text("Text~\\cite{missing}.\n", encoding="utf-8")
            issues = validate_citations([tex], bib)
            self.assertIn("Missing bibliography entry: missing", issues)

    def test_latex_validator_detects_missing_input(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            tex = root / "main.tex"
            tex.write_text("\\documentclass[conference]{IEEEtran}\n\\input{missing}\n\\bibliography{references}\n", encoding="utf-8")
            issues = validate_latex(tex)
            self.assertTrue(any("Missing input file" in issue for issue in issues))


if __name__ == "__main__":
    unittest.main()

import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class Phase7Tests(unittest.TestCase):
    def test_required_repository_directories_exist(self):
        required = {
            "references", "workflows", "templates", "scripts", "schemas",
            "assets", "docs", ".github", "tests", "research-output"
        }
        actual = {path.name for path in ROOT.iterdir() if path.is_dir()}
        self.assertTrue(required.issubset(actual))

    def test_nine_workflows_are_linked_from_skill(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        workflows = sorted((ROOT / "workflows").glob("*.md"))
        self.assertEqual(9, len(workflows))
        for workflow in workflows:
            heading = workflow.read_text(encoding="utf-8").splitlines()[0]
            self.assertTrue(heading.startswith("# Stage "))
            self.assertIn("detailed instructions live in `workflows/`", skill.lower())

    def test_required_traceability_output_files_exist(self):
        evidence = ROOT / "research-output" / "project-name" / "04-evidence"
        required = {
            "evidence-matrix.md", "source-catalog.md", "claim-traceability.md",
            "experiment-evidence.md", "dataset-evidence.md", "evidence-summary.md"
        }
        self.assertEqual(required, {path.name for path in evidence.glob("*.md")})

    def test_skill_fixes_output_folder_inside_source_repository(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("<repository-root>/ieee-research-paper/", skill)
        self.assertIn("source-repo/", skill)
        self.assertIn("└── ieee-research-paper/", skill)

    def test_skill_defines_external_browser_usage(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("External Research and Browser Capabilities", skill)
        self.assertIn("Ask for approval", skill)
        self.assertIn("Do not upload source-code files", skill)

    def test_scripts_support_command_line_help(self):
        scripts = [
            "repository_inventory.py", "evidence_indexer.py",
            "citation_validator.py", "latex_validator.py",
            "paper_consistency_checker.py"
        ]
        for name in scripts:
            with self.subTest(name=name):
                result = subprocess.run(
                    [sys.executable, str(ROOT / "scripts" / name), "--help"],
                    capture_output=True,
                    text=True,
                    cwd=ROOT,
                )
                self.assertEqual(0, result.returncode)


if __name__ == "__main__":
    unittest.main()

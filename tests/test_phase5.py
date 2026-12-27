import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class Phase5Tests(unittest.TestCase):
    def test_documentation_files_exist(self):
        required = {"installation.md", "usage.md", "architecture.md", "faq.md"}
        actual = {path.name for path in (ROOT / "docs").glob("*.md")}
        self.assertTrue(required.issubset(actual))

    def test_install_command_is_documented(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        docs = (ROOT / "docs" / "installation.md").read_text(encoding="utf-8")
        command = "npx skills add pranav-illendula/ieee-research-paper"
        self.assertIn(command, readme)
        self.assertIn(command, docs)

    def test_github_validation_workflow_exists(self):
        workflow = ROOT / ".github" / "workflows" / "validate.yml"
        self.assertTrue(workflow.is_file())
        text = workflow.read_text(encoding="utf-8")
        self.assertIn("python -m unittest discover -s tests -v", text)


if __name__ == "__main__":
    unittest.main()

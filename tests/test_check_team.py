"""Break a copy of the repository in one way at a time and check that the tool sees it."""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from check_team import check  # noqa: E402


class CheckTeamTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name) / "repo"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def edit(self, name, old, new):
        path = self.root / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def assert_only(self, part):
        found = check(self.root)
        self.assertEqual(len(found), 1, found)
        self.assertIn(part, found[0])

    def test_repository_is_complete(self):
        self.assertEqual(check(self.root), [])

    def test_agent_without_approval_section(self):
        self.edit("agents/orchestrator/AGENTS.md", "## Approval", "## Other")
        self.assert_only("missing section 'Approval'")

    def test_autonomy_out_of_range(self):
        self.edit("agents/orchestrator/card.yaml", "autonomy: 2", "autonomy: 9")
        self.assert_only("autonomy must be 1 to 4")

    def test_agent_with_no_action_that_waits(self):
        self.edit("agents/shopping-researcher/card.yaml", "[contact a seller]", "[]")
        self.assert_only("waits for a person")

    def test_case_for_unknown_agent(self):
        self.edit("evals/cases.yaml", "agent: vault-keeper", "agent: ghost")
        self.assert_only("unknown agent 'ghost'")

    def test_skill_name_differs_from_folder(self):
        self.edit("skills/inbox-triage/SKILL.md", "name: inbox-triage", "name: inbox")
        self.assert_only("skills/inbox-triage")

    def test_broken_link(self):
        self.edit("docs/setup.md", "../evals/README.md", "../evals/gone.md")
        self.assert_only("broken link ../evals/gone.md")


if __name__ == "__main__":
    unittest.main()

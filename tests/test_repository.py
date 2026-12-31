import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RepositoryTests(unittest.TestCase):
    def test_json_files_parse(self):
        for path in ROOT.rglob("*.json"):
            with self.subTest(path=path.relative_to(ROOT)):
                json.loads(path.read_text())

    def test_configuration_examples_contain_no_machine_paths(self):
        for path in (ROOT / "configs").rglob("*"):
            if path.is_file():
                content = path.read_text()
                with self.subTest(path=path.relative_to(ROOT)):
                    self.assertNotIn("/home/", content)
                    self.assertNotIn("BEGIN OPENSSH PRIVATE KEY", content)

    def test_essential_docs_and_workflow_exist(self):
        for relative in (
            "README.md",
            "docs/ARCHITECTURE.md",
            "docs/INSTALLATION.md",
            "docs/SECURITY.md",
            ".github/workflows/validate.yml",
        ):
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file())

    def test_workflow_uses_immutable_actions_and_read_only_permissions(self):
        workflow = (ROOT / ".github/workflows/validate.yml").read_text()
        actions = re.findall(r"(?m)^\s+uses:\s*([^\s#]+)", workflow)

        self.assertTrue(actions)
        for action in actions:
            with self.subTest(action=action):
                self.assertRegex(action, r"@[0-9a-f]{40}$")
        self.assertRegex(workflow, r"(?m)^permissions:\s*\n\s+contents:\s+read\s*$")

    def test_documented_skill_catalog_exists(self):
        skill_names = (
            "actions-troubleshooting",
            "backup-restore",
            "documentation-maintenance",
            "issue-management",
            "linux-mint-user-operations",
            "mcp-server-audit",
            "package-selection",
            "pull-request-review",
            "release-management",
            "repository-review",
            "resource-research",
            "safe-dotfiles-change",
            "security-scan",
        )
        for name in skill_names:
            path = ROOT / ".github/skills" / name / "SKILL.md"
            with self.subTest(skill=name):
                self.assertTrue(path.is_file())
                self.assertRegex(path.read_text(), rf"(?m)^name: {re.escape(name)}$")

    def test_local_markdown_links_resolve(self):
        for source in ROOT.rglob("*.md"):
            content = source.read_text()
            for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", content):
                if target.startswith(("https://", "http://", "mailto:", "#")):
                    continue
                path = target.split("#", 1)[0]
                if path:
                    with self.subTest(source=source.relative_to(ROOT), target=target):
                        self.assertTrue((source.parent / path).exists())


if __name__ == "__main__":
    unittest.main()

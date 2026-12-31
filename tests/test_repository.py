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
            "browser-automation",
            "documentation-maintenance",
            "dotfiles-installation",
            "dotfiles-validation",
            "issue-management",
            "linux-mint-user-operations",
            "license-compliance",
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

    def test_ai_role_prompts_and_profiles_exist(self):
        agent_files = list((ROOT / ".github/agents").glob("*.agent.md"))
        prompt_files = list((ROOT / "prompts").glob("*.md"))
        skill_files = list((ROOT / ".github/skills").glob("*/SKILL.md"))
        self.assertEqual(len(agent_files), 15)
        self.assertEqual(len(prompt_files), 15)
        self.assertEqual(len(skill_files), 17)

        role_names = (
            "architect",
            "repository-manager",
            "devops-operations",
            "dotfiles-maintenance",
            "mcp-security-auditor",
            "documentation",
            "dependency-management",
            "release-management",
            "ci-troubleshooting",
            "browser-automation",
            "backup-recovery",
            "license-compliance",
        )
        for name in role_names:
            matches = list((ROOT / ".github/agents").glob(f"*{name}*.agent.md"))
            with self.subTest(name=name):
                self.assertTrue(matches)

        prompt_names = (
            "principal-architect",
            "open-source-research",
            "github-repository-manager",
            "github-security-auditor",
            "devops-operations",
            "linux-mint-support",
            "dotfiles-maintenance",
            "mcp-security-auditor",
            "documentation-maintenance",
            "dependency-management",
            "release-management",
            "ci-troubleshooting",
            "browser-automation",
            "backup-recovery",
            "license-compliance",
        )
        for name in prompt_names:
            with self.subTest(prompt=name):
                self.assertTrue((ROOT / "prompts" / f"{name}.md").is_file())

    def test_architecture_directories_and_templates_exist(self):
        for relative in (
            "VERSION",
            "prompts",
            "templates/bashrc.local.example",
            "templates/gitconfig.local.example",
            "templates/environment.example",
            "packages/manifest.tsv",
            "mcp/README.md",
            "browser/README.md",
            "sandbox/README.md",
            "security/approval-required.md",
            "scripts/bootstrap.sh",
            "scripts/validate.sh",
            "scripts/backup.sh",
        ):
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).exists())

    def test_no_high_confidence_secret_patterns_in_source(self):
        patterns = (
            r"BEGIN (?:RSA |EC |DSA |OPENSSH )?PRIVATE KEY",
            r"\bgh[pousr]_[A-Za-z0-9]{20,}",
            r"\bAKIA[0-9A-Z]{16}\b",
        )
        for path in ROOT.rglob("*"):
            if (
                not path.is_file()
                or ".git" in path.parts
                or "tests" in path.parts
                or "__pycache__" in path.parts
            ):
                continue
            try:
                content = path.read_text()
            except UnicodeDecodeError:
                continue
            for pattern in patterns:
                with self.subTest(path=path.relative_to(ROOT), pattern=pattern):
                    self.assertIsNone(re.search(pattern, content))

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

    def test_markdown_hygiene(self):
        for source in ROOT.rglob("*.md"):
            if ".git" in source.parts:
                continue
            lines = source.read_text().splitlines()
            for number, line in enumerate(lines, start=1):
                with self.subTest(source=source.relative_to(ROOT), line=number):
                    self.assertFalse(line.endswith((" ", "\t")))


if __name__ == "__main__":
    unittest.main()

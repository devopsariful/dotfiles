import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "scripts" / "install.sh"
RESTORE = ROOT / "scripts" / "restore.sh"


class InstallerTests(unittest.TestCase):
    def run_script(self, script, home, *args):
        env = os.environ | {"HOME": str(home)}
        return subprocess.run(
            ["bash", str(script), *args],
            env=env,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_dry_run_does_not_create_files(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            result = self.run_script(INSTALLER, home, "--dry-run")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse((home / ".config").exists())

    def test_install_is_idempotent_and_scoped_to_home(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            first = self.run_script(INSTALLER, home, "--component", "shell")
            target = home / ".config/devopsariful/shell/bashrc"
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(target.read_bytes(), (ROOT / "configs/shell/bashrc").read_bytes())
            backup_count = len(list(home.glob(".local/state/**/manifest.tsv")))
            self.assertEqual(backup_count, 1)
            second = self.run_script(INSTALLER, home, "--component", "shell")
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertIn("Already current", second.stdout)
            self.assertEqual(len(list(home.glob(".local/state/**/manifest.tsv"))), backup_count)

    def test_replacement_is_backed_up_and_restorable(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            target = home / ".config/devopsariful/shell/bashrc"
            target.parent.mkdir(parents=True)
            target.write_text("user content\n")
            installed = self.run_script(INSTALLER, home, "--component", "shell")
            self.assertEqual(installed.returncode, 0, installed.stderr)
            backups = list(home.glob(".local/state/devopsariful-dotfiles/backups/*"))
            self.assertEqual(len(backups), 1)
            restored = self.run_script(RESTORE, home, str(backups[0]))
            self.assertEqual(restored.returncode, 0, restored.stderr)
            self.assertEqual(target.read_text(), "user content\n")

    def test_refuses_symlinked_configuration_root(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            home = base / "home"
            external = base / "external"
            home.mkdir()
            external.mkdir()
            (home / ".config").symlink_to(external, target_is_directory=True)
            result = self.run_script(INSTALLER, home)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("symlinked directory", result.stderr)
            self.assertFalse((external / "devopsariful").exists())


if __name__ == "__main__":
    unittest.main()

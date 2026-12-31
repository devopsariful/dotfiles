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

    def test_version_and_install_log_are_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            version = self.run_script(INSTALLER, home, "--version")
            self.assertEqual(version.returncode, 0, version.stderr)
            self.assertIn((ROOT / "VERSION").read_text().strip(), version.stdout)

            log = home / "install.log"
            result = self.run_script(INSTALLER, home, "--dry-run", "--log", str(log))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Dotfiles", log.read_text())

    def test_local_template_component_is_opt_in_and_restorable(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            result = self.run_script(INSTALLER, home, "--component", "local")
            shell_target = home / ".config/devopsariful/local/bashrc.local.example"
            git_target = home / ".config/devopsariful/local/gitconfig.local.example"
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(
                shell_target.read_bytes(),
                (ROOT / "templates/bashrc.local.example").read_bytes(),
            )
            self.assertEqual(
                git_target.read_bytes(),
                (ROOT / "templates/gitconfig.local.example").read_bytes(),
            )
            backups = list(home.glob(".local/state/devopsariful-dotfiles/backups/*"))
            self.assertEqual(len(backups), 1)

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
            self.assertIn("Pre-restore backup for undo:", restored.stdout)
            rollback = next(home.glob(".local/state/devopsariful-dotfiles/backups/*-restore-*"))
            undone = self.run_script(RESTORE, home, str(rollback))
            self.assertEqual(undone.returncode, 0, undone.stderr)
            self.assertEqual(target.read_bytes(), (ROOT / "configs/shell/bashrc").read_bytes())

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

    def test_restore_refuses_symlinked_configuration_root(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            home = base / "home"
            external = base / "external"
            backup = home / ".local/state/devopsariful-dotfiles/backups/test-backup"
            saved = backup / "files/.config/devopsariful/shell/bashrc"
            saved.parent.mkdir(parents=True)
            external.mkdir()
            (home / ".local/state/devopsariful-dotfiles/backups").mkdir(
                parents=True, exist_ok=True
            )
            (home / ".config").symlink_to(external, target_is_directory=True)
            saved.write_text("restored content\n")
            (backup / "manifest.tsv").write_text(
                "present\t.config/devopsariful/shell/bashrc\n"
            )

            result = self.run_script(RESTORE, home, str(backup))

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("symlinked configuration directory", result.stderr)
            self.assertFalse((external / "devopsariful").exists())

    def test_restore_refuses_symlink_target(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            external = home / "external-file"
            target = home / ".config/devopsariful/shell/bashrc"
            backup = home / ".local/state/devopsariful-dotfiles/backups/test-backup"
            saved = backup / "files/.config/devopsariful/shell/bashrc"
            target.parent.mkdir(parents=True)
            saved.parent.mkdir(parents=True)
            external.write_text("external user content\n")
            target.symlink_to(external)
            saved.write_text("restored content\n")
            (backup / "manifest.tsv").write_text(
                "present\t.config/devopsariful/shell/bashrc\n"
            )

            result = self.run_script(RESTORE, home, str(backup))

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Refusing to replace symlink", result.stderr)
            self.assertEqual(external.read_text(), "external user content\n")
            self.assertTrue(target.is_symlink())

    def test_restore_dry_run_does_not_change_files(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            target = home / ".config/devopsariful/shell/bashrc"
            backup = home / ".local/state/devopsariful-dotfiles/backups/test-backup"
            saved = backup / "files/.config/devopsariful/shell/bashrc"
            target.parent.mkdir(parents=True)
            saved.parent.mkdir(parents=True)
            target.write_text("current content\n")
            saved.write_text("previous content\n")
            (backup / "manifest.tsv").write_text(
                "present\t.config/devopsariful/shell/bashrc\n"
            )

            result = self.run_script(RESTORE, home, "--dry-run", str(backup))

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Would restore", result.stdout)
            self.assertEqual(target.read_text(), "current content\n")
            self.assertFalse(any(backup.parent.glob("*-restore-*")))

    def test_restore_undo_preserves_files_removed_by_restore(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            target = home / ".config/devopsariful/shell/bashrc"
            backup = home / ".local/state/devopsariful-dotfiles/backups/test-backup"
            target.parent.mkdir(parents=True)
            backup.mkdir(parents=True)
            target.write_text("current user content\n")
            (backup / "manifest.tsv").write_text(
                "absent\t.config/devopsariful/shell/bashrc\n"
            )

            restored = self.run_script(RESTORE, home, str(backup))

            self.assertEqual(restored.returncode, 0, restored.stderr)
            self.assertFalse(target.exists())
            rollback = next(home.glob(".local/state/devopsariful-dotfiles/backups/*-restore-*"))
            undone = self.run_script(RESTORE, home, str(rollback))
            self.assertEqual(undone.returncode, 0, undone.stderr)
            self.assertEqual(target.read_text(), "current user content\n")


if __name__ == "__main__":
    unittest.main()

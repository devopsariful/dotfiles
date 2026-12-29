# Backup and recovery

## What the installer backs up

Before replacing a differing file in `~/.config/devopsariful/`, the installer
copies it under `~/.local/state/devopsariful-dotfiles/backups/` and records
whether each managed path existed. A fresh install also records absent paths
so restore can remove files created by that transaction.

## Restore an installer transaction

1. Review the backup directory named by the installer.
2. Preview the changes with
   `bash scripts/restore.sh --dry-run "$HOME/.local/state/devopsariful-dotfiles/backups/BACKUP_NAME"`.
3. If the preview is correct, run
   `bash scripts/restore.sh "$HOME/.local/state/devopsariful-dotfiles/backups/BACKUP_NAME"`.
4. The helper first saves the current managed files to a new local backup.
   Confirm the target files have the expected previous content.

Restore accepts only backups within the dedicated state directory and the
installer's known file targets. It refuses symlinked configuration
directories and targets to avoid writing outside the managed home-directory
area. The reported `Pre-restore backup for undo` folder contains the files as
they were immediately before the restore. If you need to undo the restore,
preview and restore that folder using the same commands above. It does not
restore files outside the managed namespace.

## What is not backed up

The installer does not back up the repository, full home directory,
credentials, browser data, application state, or operating system. Keep a
separate user-controlled backup using a GUI backup application or other
trusted process. Never put that backup in this repository, regardless of its
current visibility.

## Limitations

No retention policy, encrypted backup, off-site copy, graphical restore
wizard, or disaster-recovery drill is implemented. Backups remain local unless
the user separately chooses and reviews another destination.

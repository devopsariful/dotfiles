# Installation

## Scope

The optional installer copies reference files into the dedicated user-level
directory `~/.config/devopsariful/`. It does not activate them, install
applications, read other personal files, request root access, or modify
machine-wide configuration.

## Review and run

From a clone of this repository:

```sh
bash scripts/install.sh --dry-run
bash scripts/install.sh
```

To select one component:

```sh
bash scripts/install.sh --component shell
bash scripts/install.sh --component git
```

The installer reports each destination. Existing files that differ are copied
to `~/.local/state/devopsariful-dotfiles/backups/` before replacement. Identical
files are left alone. Keep the repository in place only while running the
installer; installed files are copies, not links.

## Restore

Use the exact backup directory printed by the installer:

```sh
bash scripts/restore.sh "$HOME/.local/state/devopsariful-dotfiles/backups/BACKUP_NAME"
```

Restore is restricted to backups under the dedicated state directory and
targets under `~/.config/devopsariful/`. Inspect the selected backup before
restoring. Preview it first:

```sh
bash scripts/restore.sh --dry-run "$HOME/.local/state/devopsariful-dotfiles/backups/BACKUP_NAME"
```

The helper refuses symlinked configuration paths. The sample shell and Git
files are not automatically sourced or activated; users decide whether and
how to use them. Before changing files, restore saves the current managed
files in a separate backup folder and reports where to find it if you need to
undo the operation.

## Limits

No dependency installation, offline package provisioning, graphical
application deployment, unattended mode, or Linux Mint desktop configuration
is implemented. These require separate, explicit design and validation. Do
not run this installer with elevated privileges.

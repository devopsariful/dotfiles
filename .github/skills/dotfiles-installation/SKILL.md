---
name: dotfiles-installation
description: Installs or previews only selected, opt-in dotfiles components.
---

# Dotfiles installation

## Purpose
Copy reviewed example files into the dedicated user configuration directory.

## Scope and required inputs
Use `--dry-run`, one documented component, and a temporary or normal HOME
when the user authorizes installation.

## Allowed operations
Use the repository bootstrap or install script. Back up differing managed
files and verify dependencies, versions, and destinations.

## Prohibited operations
No elevation, package installation, system configuration, activation,
machine-wide writes, or silent overwrite.

## Workflow
Run dry-run, review output, run the selected component in unattended or
interactive mode, and save the printed backup/restore path.

## Validation
Check shell syntax and temporary-home tests. Confirm targets contain the
selected example and that no other personal file changed.

## Expected output and failure handling
Return component, destinations, backup, and restore instructions. Stop on
symlink, dependency, source, or target-safety errors.

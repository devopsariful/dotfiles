---
name: backup-restore
description: Guide safe backup and restore of the repository's managed user configuration.
---

# Backup and restore

## Purpose
Help a user understand the limited backup made by this repository's optional
configuration helper.

## Scope and inputs
Use only a backup path printed by the helper and files within its documented
managed configuration namespace.

## Allowed operations
Explain the dry-run preview, local backup location, restore, and undo flow.
For code changes, test with a temporary home directory.

## Prohibited operations
Do not treat this helper as a full computer backup. Never restore an edited
manifest, follow symlinks, overwrite unrelated files, or delete user backups.

## Workflow and validation
Review the exact backup path, preview before restore, and verify only the
managed target files. Keep an undo backup before applying a restore.

## Expected output and failure handling
State which files the helper covers and what it does not cover. Stop on a
symlink, path mismatch, missing file, or failed check; preserve user data.

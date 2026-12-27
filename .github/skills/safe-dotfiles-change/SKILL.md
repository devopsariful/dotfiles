---
name: safe-dotfiles-change
description: Make and validate portable, user-level dotfiles changes safely.
---

# Safe dotfiles change

## Purpose
Implement an optional and reversible configuration change in this repository.

## Scope and inputs
Use the requested behavior, relevant templates, and existing validation.

## Allowed operations
Edit portable examples and repository scripts that target a dedicated
subdirectory under `$HOME`.

## Prohibited operations
Never add secrets, personal state, host-specific values, global configuration,
implicit package installs, or destructive overwrite behavior.

## Workflow and validation
Inspect related files, make the smallest change, provide dry-run and recovery
where state changes are involved, and test using a temporary home directory.

## Expected output and failure handling
Summarize changed behavior and actual validation. On conflict or failed
validation, preserve user data and report the precise failure.

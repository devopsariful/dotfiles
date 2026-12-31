---
name: dotfiles-validation
description: Validates dotfiles behavior in disposable homes and offline tests.
---

# Dotfiles validation

## Purpose
Verify installation, restore, and repository safety behavior.

## Scope and required inputs
Use the repository scripts and a disposable HOME. Identify the component
and scenario being tested.

## Allowed operations
Run syntax checks, temporary-home unit tests, dry-run previews, and local
configuration hygiene checks.

## Prohibited operations
Do not test against the real HOME, run elevated commands, or weaken safety
checks to make a test pass.

## Workflow
Inspect the implementation, run the smallest relevant tests, then run the
repository offline validator.

## Validation
Require all executed checks to pass. Record tests not available or not run.

## Expected output and failure handling
Report exact commands, pass/fail evidence, changed files, and remaining
compatibility limits.

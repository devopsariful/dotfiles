---
name: release-management
description: Prepare a reproducible release proposal without publishing or changing repository settings.
---

# Release management

## Purpose
Prepare release notes and a validation checklist for a requested repository
release.

## Scope and inputs
Use the current branch history, changelog, version policy, license status,
and passing acceptance checks.

## Allowed operations
Draft release notes and verify that the source revision and referenced
artifacts exist.

## Prohibited operations
Do not create a tag, publish a release, upload artifacts, change visibility,
or announce a release without explicit user authorization.

## Workflow and validation
Summarize user-visible changes, compatibility limits, known issues, and
checks. Confirm that no secret or private operational data is included.

## Expected output and failure handling
Return a ready-to-review draft and list unresolved blockers. Do not describe
a draft as published.

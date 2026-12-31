---
name: pull-request-review
description: Review a pull request diff and acceptance evidence without making unauthorized changes.
---

# Pull request review

## Purpose
Review the proposed change for scope, behavior, safety, and required checks.

## Scope and inputs
Read the pull-request diff, related implementation and tests, applicable
repository instructions, and actual check results.

## Allowed operations
Read the proposal and run focused, non-destructive validation where possible.

## Prohibited operations
Do not approve, merge, close, push to, or update the pull request unless
explicitly requested. Never claim checks passed without run evidence.

## Workflow and validation
Look for correctness and regressions first, then scope, secrets, permissions,
and documentation. Confirm required checks apply to the proposed head commit.
Report findings before general observations.

## Expected output and failure handling
Give actionable findings with evidence and severity, followed by checks
actually observed. Say when a check is unavailable or still running.

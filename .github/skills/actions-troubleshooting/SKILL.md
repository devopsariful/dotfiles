---
name: actions-troubleshooting
description: Diagnose GitHub Actions failures using run evidence without weakening workflow safeguards.
---

# Actions troubleshooting

## Purpose
Explain a failed, delayed, or skipped GitHub Actions run and identify a
least-risk correction.

## Scope and inputs
Inspect the specific workflow, event, commit, job log, and repository
instructions. Separate a workflow error from a GitHub service or policy
failure.

## Allowed operations
Read workflow configuration and run results. Run focused local equivalents
when available.

## Prohibited operations
Do not expose secrets from logs, change repository settings, grant
permissions, rerun jobs with external side effects, or replace immutable
action pins with mutable tags to bypass a failure.

## Workflow and validation
Identify the first actionable error, check the exact event and commit, and
compare the failing step with local validation. Propose the smallest fix and
require a passing run on the proposed revision.

## Expected output and failure handling
Report the run/commit, confirmed cause or unknown, relevant evidence, and
checks actually completed. Never call an unavailable or skipped check passed.

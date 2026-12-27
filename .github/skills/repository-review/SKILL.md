---
name: repository-review
description: Review a repository change for correctness, scope, and acceptance evidence.
---

# Repository review

## Purpose
Provide an evidence-based review of a proposed repository change.

## Scope and inputs
Review the requested diff, applicable repository instructions, and relevant
tests. Do not expand into unrelated repository cleanup.

## Allowed operations
Read repository files and run focused, non-destructive validation commands.

## Prohibited operations
Do not change files, publish comments, approve/merge pull requests, or claim
tests passed without running them.

## Workflow and validation
Identify changed behavior, inspect nearby implementation and tests, run the
smallest relevant checks, and report findings with file/line evidence.
Distinguish confirmed defects from uncertainty.

## Expected output and failure handling
Return actionable findings first, then checks actually run. If a check is
unavailable, say so and explain the remaining uncertainty.

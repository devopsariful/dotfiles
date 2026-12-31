---
name: security-scan
description: Run and interpret available repository security checks without suppressing or dismissing findings.
---

# Security scan

## Purpose
Assess a repository change using the security checks actually available in
the current environment.

## Scope and inputs
Use the requested paths, repository policy, scanner descriptions, and exact
results. Keep source code and secret values private.

## Allowed operations
Run authorized local or GitHub security checks and inspect findings without
changing alert state.

## Prohibited operations
Do not reveal detected secret values, dismiss alerts, mark findings false
positive, or claim a clean scan when a scanner was unavailable or skipped.

## Workflow and validation
Scan changed files before handoff. Triage findings against the changed code,
fix confirmed issues, and rerun checks after material fixes. Record tool
availability and errors accurately.

## Expected output and failure handling
Report findings, paths, remediation, and scanner status without exposing
secret values. Escalate unresolved high-impact risk plainly.

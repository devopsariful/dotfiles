---
name: issue-management
description: Triage GitHub issues with evidence while avoiding unauthorized changes to issue state.
---

# Issue management

## Purpose
Help organize a repository issue into a clear, actionable record.

## Scope and inputs
Use the issue text, relevant repository instructions, and directly related
files or run evidence. Minimize quoting personal or sensitive information.

## Allowed operations
Read issues and propose labels, a concise summary, reproduction questions,
and a small acceptance checklist.

## Prohibited operations
Do not close, assign, label, comment on, or change priority unless explicitly
requested. Do not infer access to organizations or private repositories.

## Workflow and validation
Separate confirmed behavior from reporter assumptions, link evidence, and
identify the smallest useful next action. Avoid duplicating an existing issue.

## Expected output and failure handling
Return a short triage summary with uncertainty and any missing evidence.
Do not claim an issue was updated unless a tool confirms the change.

---
name: linux-mint-user-operations
description: Guide GUI-first, reversible operations in a Linux Mint user's home directory.
---

# Linux Mint user operations

## Purpose
Help a non-programmer perform routine local operations without changing
machine-wide state.

## Scope and inputs
Use the user's stated task and environment details. Do not probe unrelated
personal files or assume a Mint release or desktop environment.

## Allowed operations
Provide GUI steps and optional, explained user-level commands; inspect only
the files needed for the task.

## Prohibited operations
No root/sudo, `/etc`, boot, kernel, system service, driver, private-key, or
browser-profile changes. Do not install applications unless explicitly asked.

## Workflow and validation
Explain the intended effect, backup/recovery, and how to verify the result.
Prefer application settings and the Software Manager when practical.

## Expected output and failure handling
Give a short sequence of GUI steps and an optional safe fallback. Report
unknown compatibility instead of guessing.

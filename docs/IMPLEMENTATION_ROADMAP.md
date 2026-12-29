# Implementation roadmap

## Phase 1 — Safe repository foundation

**Implemented:** repository guidance, user-level sample configs, opt-in
installer and restore helper, temporary-home tests, minimal Actions workflow,
and initial security/architecture documentation.

**Acceptance caveat:** a manual Actions run passed on the current `main`
commit with the immutable checkout pin. The latest push-triggered run for
that commit failed before jobs started, and earlier push runs returned
`action_required`. The cause is unknown; verify push and pull-request triggers
without weakening the pin.

## Phase 2 — Complete evidence-based resource research

Research all categories in the master directive from official sources.
Populate verified pricing, license, release/date, platform, GUI, resource,
maintenance, security, lock-in, and alternative fields. Keep unknowns explicit
and score only evidenced properties.

## Phase 3 — GUI-first operational design

Test representative non-programmer flows for Git review, documentation,
package discovery, backup, API/database/container management, and monitoring.
Choose the smallest toolset and publish screenshots or accurate step-by-step
guides only after actual testing.

## Phase 4 — Sandboxed optional integrations

Select and test a disposable sandbox. Review each AI/MCP integration in
isolation and implement only least-privileged optional examples. Do not expose
host files, credentials, browser profiles, or writable GitHub permissions by
default.

## Phase 5 — Linux Mint deployment and audit

Test fresh/existing/repeated installs and restoration on a specified,
supported Linux Mint release. Complete automated Actions checks, independent
security/research audit, backup/restore drill, and documentation reconciliation.

Do not mark a phase complete based on proposed documentation alone.

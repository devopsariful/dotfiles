# Implementation roadmap

## Phase 1 — Safe repository foundation

**Implemented:** repository guidance, user-level sample configs, opt-in
installer and restore helper, temporary-home tests, minimal Actions workflow,
and initial security/architecture documentation.

**Acceptance evidence:** a pull-request run and the push run on its merged
commit passed with the immutable checkout pin on 2026-12-29. Repository tests
now also guard immutable Action references, read-only permissions, and the
documented skill catalog. Earlier push failures remain unexplained; continue
requiring passing checks and do not weaken the immutable pin to work around
an unknown failure.

## Phase 2 — Complete evidence-based resource research

Research all categories in the master directive from official sources.
Populate verified pricing, license, release/date, platform, GUI, resource,
maintenance, security, lock-in, and alternative fields. Keep unknowns explicit
and score only evidenced properties.

**Progress:** release/license metadata and GitHub Copilot and Actions plan
details were refreshed from primary sources on 2026-12-31. The candidate audit
remains incomplete; no candidate has been promoted to the core stack.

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

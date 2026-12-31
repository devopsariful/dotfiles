# Changelog

## Unreleased

- Added modular bootstrap, backup, validation, component, log, version,
  interactive, and unattended entry points for the existing user-level helper.
- Added local override templates, package manifest, MCP, browser, sandbox,
  approval, prompt, and documentation-security guidance.
- Added eleven additional agent profiles and four additional focused skills
  for the complete role and task catalog.
- Added focused Copilot skills for Actions troubleshooting, backup/restore,
  documentation, issue and pull-request handling, MCP review, package
  selection, release preparation, resource research, and security scans.
- Added offline checks that require immutable GitHub Action references,
  read-only workflow permissions, and the complete documented skill catalog.
- Refreshed selected primary-source research and the checkout action version
  record on 2026-12-31; the full resource, Mint, GUI, and sandbox audits remain
  open.
- Added user-level example configurations, a dry-run installer, backup and
  restore helpers, offline tests, Copilot guidance, and initial architecture
  and security documentation.
- Added a read-only Actions validation workflow with an immutable checkout
  pin. Pull-request and push runs passed on 2026-12-29; earlier startup
  failures remain unexplained.
- Restore helper now validates configuration paths before writing, rejects
  symlinked targets, supports a dry-run preview, and saves an undo copy before
  restoring; temporary-home tests cover these safety behaviors.

This changelog describes repository changes, not validation claims. See
[validation scope](VALIDATION.md) for observed evidence.

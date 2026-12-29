# Changelog

## Unreleased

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

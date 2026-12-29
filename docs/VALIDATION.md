# Validation scope

Offline Python tests exercise the installer with a temporary home directory,
dry-run behavior, idempotence, backup/restore, and basic repository hygiene.
Shell syntax is checked with `bash -n`.

The repository has a read-only GitHub Actions workflow. On 2026-12-29, a
manually dispatched run passed on current `main` commit
`ca35989531a49cf32f53c5082c9dc3e51218e56c`; the latest push-triggered run
for that same commit failed before any job began. Earlier push runs returned
`action_required`. Therefore manual dispatch is evidenced, but push and
pull-request acceptance remain unconfirmed. See the
[run-by-run report](FINAL_VALIDATION_REPORT.md).

Local validation does **not** establish compatibility with a physical Linux
Mint desktop, test GUI usability, inspect every external resource's current
terms, evaluate untrusted MCP servers, or prove that a GitHub-hosted service
will remain available. Changes made after the cited commit have not been
validated by GitHub Actions.

# Validation scope

Offline Python tests exercise the installer with a temporary home directory,
dry-run behavior, idempotence, backup/restore, and basic repository hygiene.
Shell syntax is checked with `bash -n`.

The repository has a read-only GitHub Actions workflow. The setup-guide
change was merged as commit `65fc32fc6d9e2956748e35d3a936569833bbc2e4` on
2026-12-29. Its pull-request run and the push run on the merged commit both
passed. Earlier commits had intermittent startup failures (`action_required`
and `startup_failure`); their cause is unknown, but the latest recorded push
and pull-request checks started and passed. See the
[run-by-run report](FINAL_VALIDATION_REPORT.md).

Local validation does **not** establish compatibility with a physical Linux
Mint desktop, test GUI usability, inspect every external resource's current
terms, evaluate untrusted MCP servers, or prove that a GitHub-hosted service
will remain available. This is a checkpoint, not a live status page: check
the **Actions** tab for the latest run and require passing checks for each
new pull request.

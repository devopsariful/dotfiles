# Validation scope

Offline Python tests exercise the installer with a temporary home directory,
dry-run behavior, idempotence, backup/restore, and basic repository hygiene.
Shell syntax is checked with `bash -n`.

There is currently no GitHub Actions workflow, so Actions acceptance is not
implemented or verified. This local validation does **not** establish
compatibility with a physical Linux Mint desktop, test GUI usability, inspect
every external resource's current terms, evaluate untrusted MCP servers, or
prove that a GitHub-hosted service will remain available. Those checks remain
open. Only report GitHub Actions as passing after an actual workflow run
completes successfully.

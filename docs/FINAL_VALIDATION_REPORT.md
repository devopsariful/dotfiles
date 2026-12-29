# Validation report

## Local validation

On 2026-12-27, the following completed successfully in the repository clone:

- `bash -n scripts/install.sh scripts/restore.sh`
- `python3 -m unittest discover -s tests -v` — six tests passed
- `git diff --check`

On 2026-12-29, after the documentation corrections in this worktree:

- `bash -n scripts/install.sh scripts/restore.sh`
- `python3 -m unittest discover -s tests -v` — eight tests passed
- `git diff --check`

These are local results for this worktree. They do not validate these
documentation changes in GitHub Actions.

The tests cover dry-run non-mutation, scoped install, idempotence, backup and
restore, basic configuration hygiene, expected documentation, and workflow
presence.

## GitHub Actions

Observed on 2026-12-29:

- Current `main` commit `ca35989531a49cf32f53c5082c9dc3e51218e56c`:
  manually dispatched run [52128147065](https://github.com/devopsariful/dotfiles/actions/runs/52128147065)
  completed successfully. Checkout, shell syntax, and offline-test steps all
  passed.
- A push-triggered run for the same commit,
  [52126249936](https://github.com/devopsariful/dotfiles/actions/runs/52126249936),
  ended `startup_failure` with no jobs. The cause is unknown.
- Earlier push runs with the immutable checkout reference ended
  `action_required`; a manual run later succeeded with that same reference.
- The current workflow pins `actions/checkout` to commit
  `11bd71901bbe5b1630ceea73d27597364c9af683`. This GitHub session received
  HTTP 403 when reading repository Actions policy, so the policy cause could
  not be checked.

The successful manual run proves that one dispatch on that commit worked; it
does not prove push or pull-request trigger reliability, nor does it validate
changes made after that commit.

## Not executed

No physical Linux Mint deployment, VM/container sandbox test, GUI usability
test, external resource pricing audit, MCP server evaluation, full backup
drill, CodeQL scan, or independent final security review has been completed.
This report must be updated with actual evidence as those checks are performed.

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

On the restore-safety change branch, local validation completed:

- `bash -n scripts/install.sh scripts/restore.sh`
- `python3 -m unittest discover -s tests -v` — twelve tests passed, including
  restore dry-run, symlink refusal, and rollback of the restore operation
- `git diff --check`

The pull-request and merged-push Actions runs are the acceptance evidence for
this restore-safety change; this report is a dated checkpoint and does not
self-update on future pushes.

On 2026-12-31, the current worktree completed:

- `bash -n scripts/install.sh scripts/restore.sh`
- `python3 -m unittest discover -s tests -v` — fourteen tests passed
- `git diff --check`

These are local results only and do not replace the Actions result required
for each submitted revision.

The tests cover dry-run non-mutation, scoped install, idempotence, backup and
restore, basic configuration hygiene, expected documentation, and workflow
presence.

## GitHub Actions baseline

The current workflow pins `actions/checkout` to commit
`08c6903cd8c0fde910a37f88322edcfb5dd907a8` (v7.0.1) and grants read-only
repository content access.

Observed on 2026-12-29:

- The v7 update pull-request run
  [52510728360](https://github.com/devopsariful/dotfiles/actions/runs/52510728360)
  passed on head `81a6be36f89d2814bbbc938a87eaeb178c4d4d02`.
- The push run on `main` commit
  `ec76808280bbe3a709d09c024e3c2b98e8e46eae`,
  [52510808683](https://github.com/devopsariful/dotfiles/actions/runs/52510808683),
  passed.
- Earlier commits had push runs return `action_required` or
  `startup_failure`; their cause is unknown.

This is a dated evidence checkpoint, not a live status page. Verify the
Actions result for each new pull request and the corresponding push to `main`.

## Not executed

No physical Linux Mint deployment, VM/container sandbox test, GUI usability
test, complete resource pricing/license audit, MCP server evaluation, full
backup drill, CodeQL scan, or independent final security review has been
completed.

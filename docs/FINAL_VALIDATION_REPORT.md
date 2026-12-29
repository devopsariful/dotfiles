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

The tests cover dry-run non-mutation, scoped install, idempotence, backup and
restore, basic configuration hygiene, expected documentation, and workflow
presence.

## GitHub Actions baseline

The current workflow pins `actions/checkout` to commit
`11bd71901bbe5b1630ceea73d27597364c9af683` and grants read-only repository
content access.

Observed on 2026-12-29:

- The setup-guide pull-request run
  [52494953111](https://github.com/devopsariful/dotfiles/actions/runs/52494953111)
  passed on head `d5c6a7862084d1900b41c33068df9f08a572a8ce`.
- The push run on merged `main` commit
  `65fc32fc6d9e2956748e35d3a936569833bbc2e4`,
  [52495453386](https://github.com/devopsariful/dotfiles/actions/runs/52495453386),
  passed.
- Earlier commits had push runs return `action_required` or
  `startup_failure`; their cause is unknown.

This is a dated evidence checkpoint, not a live status page. Verify the
Actions result for each new pull request and the corresponding push to `main`.

## Not executed

No physical Linux Mint deployment, VM/container sandbox test, GUI usability
test, external resource pricing audit, MCP server evaluation, full backup
drill, CodeQL scan, or independent final security review has been completed.

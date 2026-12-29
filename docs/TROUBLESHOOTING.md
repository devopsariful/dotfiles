# Troubleshooting

## Installer refuses a symlink or non-file target

The installer refuses to follow or replace a symlink in its managed
configuration or backup paths. Review the path in the message and resolve it
manually before rerunning. Do not use elevated privileges.

## Installer reports no changes

The selected example files already match the repository templates. No new
backup transaction is created for an idempotent run.

## Restore reports an unsafe path or missing backup

Use the exact backup directory printed by the installer. Restore only accepts
directories under `~/.local/state/devopsariful-dotfiles/backups/` and the
known shell/Git targets. Do not edit the manifest to point outside that scope.

## GitHub Actions does not start

The current `main` commit has one successful manual run and a push-triggered
`startup_failure` with no jobs; earlier push runs returned `action_required`.
The cause is unknown. A repository owner should inspect the run details and
Actions settings in the browser. Keep the immutable action pin; do not switch
to a mutable tag to work around an unexplained failure. See
[observed validation](VALIDATION.md).

## Tests fail

From the repository clone, run `bash -n scripts/install.sh scripts/restore.sh`
and `python3 -m unittest discover -s tests -v`. Read the first failing test
and preserve its temporary test data until the issue is understood.

## Linux Mint behavior differs

Physical Mint compatibility has not yet been established. Stop before
changing global settings; capture the Mint edition/version and the exact
user-level error, excluding private paths or credentials.

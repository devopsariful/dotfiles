# devopsariful/dotfiles

Portable, user-level configuration and operating guidance for a free-first,
vendor-agnostic personal operations environment. This repository is not a
Linux installer: it does not configure the host, install applications, or
change system-wide settings.

## Principles

- Keep essential workflows usable without paid quotas or hosted AI services.
- Prefer GUI and browser workflows; command-line scripts are optional helpers.
- Keep host-specific settings, personal data, credentials, and tokens outside
  this repository.
- Make changes reviewable, backed up, reversible, and limited to `$HOME`.
- Treat GitHub Actions as the acceptance gate for repository changes.
- Give AI tools only the repository scope and permissions required for a task.

## Current implementation

The initial foundation includes:

- Copilot repository instructions and four narrowly scoped agent profiles.
- Reusable skills for repository review, GUI-first Linux Mint operations, and
  safe dotfiles changes.
- An opt-in, dry-run-capable installer for isolated example configuration
  files under `~/.config/devopsariful/`.
- Focused offline automated tests and a read-only GitHub Actions workflow.
- Architecture, installation, security, and resource-selection guidance.

The installer does not activate shell or Git configuration, install packages,
request elevated privileges, or access personal files. Review its output
before running it. See [Installation](docs/INSTALLATION.md).

## Repository map

```text
.github/       Copilot instructions, agent profiles, and skills
configs/       Portable examples only
docs/          Architecture, safety, and operating guides
scripts/       Optional user-level helpers
tests/         Offline, disposable tests
```

## Quick start

1. Use GitHub in a browser to review this repository. The merged setup-guide
   change passed both pull-request and push-triggered Actions checks. Every
   new change still needs its own successful checks before merging. See
   [validation evidence](docs/VALIDATION.md).
2. Clone it with a graphical Git client if desired.
3. Inspect the proposed changes with `bash scripts/install.sh --dry-run`.
4. Run the installer only when its proposed files and destinations are
   appropriate for your account.
5. See [the GUI quick start](docs/GUI_QUICK_START.md) for ordinary workflows.

The GitHub repository is currently private. Treat every committed file as
public-safe anyway. The scripts support Linux and other POSIX-like
environments where Bash and Python 3 are available. Linux Mint-specific
behavior has not been tested on a physical Mint installation; see
[validation scope](docs/VALIDATION.md).

## Documentation

Start with the [executive summary](docs/EXECUTIVE_SUMMARY.md), then review the
[implementation roadmap](docs/IMPLEMENTATION_ROADMAP.md) and
[open acceptance checklist](docs/CHECKLIST.md). See the
[GitHub account and organization setup guide](docs/GITHUB_ACCOUNT_AND_ORGANIZATION_SETUP.md)
for recommended settings that have not been applied. Resource status and
unknowns are in the [inventory](docs/RESOURCE_INVENTORY.md) and
[research register](docs/RESOURCE_RESEARCH.md).

## Local overrides and private data

Keep private overrides in the ignored `local/` directory, and keep secrets in
an appropriate local credential manager. Never put tokens, private keys,
machine-specific network or display settings, browser profiles, or backups in
this repository. A `.gitignore` rule is defense in depth, not a secret
management system.

## Contributing and acceptance

Changes should remain user-level, optional, and reversible. Do not claim a
resource is always free, maintained, compatible, or secure without current
primary-source evidence. Research gaps are explicitly marked in the docs.
GitHub Actions is configured and the latest recorded push and pull-request
checks passed. Use the offline tests as additional evidence, not as a
substitute for a successful Actions result on each proposed change.

## License

No repository license has been declared. Until the owner chooses one, do not
assume that others have permission to reuse or redistribute these files.

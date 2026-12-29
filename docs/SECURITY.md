# Security and privacy model

## Data boundaries

Do not commit credentials, personal files, private keys, API tokens, local
application state, hostnames, hardware details, network configuration, or
absolute personal paths. `.gitignore` reduces accidental staging but is not
a secret scanner or data-loss prevention boundary.

Keep local overrides outside tracked files (the `local/` directory is ignored)
and keep credentials in a suitable local credential manager. If a secret is
committed, revoke it immediately; deleting the file from a later commit does
not make the exposed credential safe.

## AI, MCP, and automation

- Start with no MCP integrations enabled.
- Review source, maintainer, license, permissions, network access, and data
  handling before enabling a server.
- Never grant an agent unrestricted shell, full-home filesystem access,
  browser profiles, SSH material, or GitHub write permissions by default.
- Use disposable environments for untrusted tools. Do not mount the host home
  directory or pass credentials into the sandbox.
- Require explicit human review for destructive actions, releases, repository
  visibility, branch protection, privileged app installation, and uploads of
  sensitive data.

## Repository automation

The repository has a read-only GitHub Actions workflow with
`contents: read` permissions and a third-party action pinned to a commit SHA.
The latest recorded push and pull-request checks passed on 2026-12-29.
Earlier workflow startup failures remain unexplained. Keep permissions
minimal and review actual CI results before merging; see
[validation evidence](VALIDATION.md).

## Local installation

The installer is opt-in, dry-run capable, and limited to its dedicated
configuration directory and backup state directory. It performs no
elevation. Review the script and its displayed destinations before use.

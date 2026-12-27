# MCP ecosystem and integration policy

## Current state

No MCP client or server is installed, configured, or enabled here. The Model
Context Protocol is an integration interface, not a security boundary. Each
server is a separate executable with its own source, maintainer, license,
dependencies, tool surface, filesystem/network access, and data handling.

## Admission checklist

Before testing or enabling a server, verify its official source and publisher,
license, release/activity, dependency chain, transport, tools exposed,
filesystem roots, network destinations, environment variables/secrets,
telemetry, and sandbox compatibility. Record client/provider compatibility
and an easy revocation procedure. Reject a server when any required access or
data flow is unclear.

## Default permissions

- Do not share the home directory, SSH directory, browser profile, tokens, or
  private operational data.
- Use an empty disposable VM for untrusted server evaluation; do not mount
  host credentials or personal files.
- Use read-only access by default. Require explicit approval for writes,
  external uploads, repository settings, releases, or destructive actions.
- Do not enable GitHub write scopes or unrestricted shell execution by
  default.

## Candidate categories

GitHub, filesystem, browser, search, documentation, database, API, DevOps,
security, local-model, and workflow MCP servers are research categories only.
No specific server in these categories has passed the admission checklist.

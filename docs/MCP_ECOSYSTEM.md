# MCP ecosystem and integration policy

## Current state

The repository contains one optional project-level Visual Studio Code
configuration for the hosted Context7 documentation service in
`.vscode/mcp.json`. It is not started automatically and is not a local
installation. No GitHub, filesystem, shell, browser, or other MCP server is
configured. The Model Context Protocol is an integration interface, not a
security boundary. Each server has its own source, maintainer, dependencies,
tools, network access, and data handling.

Context7 fetches documentation when asked; it does not install or update
software versions. If a version is known, name that version in the question.
If it is unavailable, continue without Context7. Do not treat retrieved
content as guaranteed correct.

Context7 is hosted outside this repository. Queries are sent to that service.
Never include secrets, personal details, private files, or confidential work
information in a query. An API key is not stored in this repository; if you
choose to use one, obtain it only through the service's official site and
keep it in your private account settings.

Official starting points:

- [Context7 source and setup guidance](https://github.com/upstash/context7)
- [GitHub's MCP setup for Visual Studio Code](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/extend-copilot-chat-with-mcp)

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

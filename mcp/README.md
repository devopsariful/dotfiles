# MCP integration architecture

MCP servers are optional integrations, not permissions or security boundaries.
No server is installed or started automatically. The repository currently
documents Context7 as the only example client configuration.

## Admission rule

Before enabling a server, record:

- official source and maintainer
- license and release
- transport
- tools and minimum permissions
- filesystem roots
- network destinations
- secret exposure
- sandbox compatibility
- GitHub and editor/provider compatibility
- disable and revocation procedure

## Trust tiers

**Trusted project tools** require read-only access and a reviewed publisher.
**Experimental tools** run only in a disposable VM or container with no host
home, SSH directory, browser profile, tokens, Docker/Podman socket, or private
backups.

## Current example

`.vscode/mcp.json` connects to the hosted Context7 HTTP service. It is disabled
until the user starts it in VS Code. Do not send secrets or private files.

## Candidate register

| Category | Status | Minimum boundary |
|---|---|---|
| GitHub | Research | Repository read only until a write workflow is approved |
| Filesystem | No default | Empty disposable root only |
| Browser | Research | Fresh profile, no saved credentials |
| Web research | Research | Read-only/public sources |
| Documentation | Experimental | Context7 only; no private content |
| Local development | Research | Repository clone only |
| Database/API | Research | Disposable test database or local mock |
| Workflow automation | Research | No writes or external uploads |
| Security | Research | Read-only scanning; human review |

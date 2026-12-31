# Context7 MCP profile

**Official source:** https://github.com/upstash/context7

**Type:** Hosted HTTP documentation service

**Transport:** HTTP at `https://mcp.context7.com/mcp`

**License:** Verify the official project license before adoption.

**Status:** Optional example only.

## Permissions

- receives documentation questions
- should not receive secrets or private repository content
- does not automatically install or update software
- may depend on hosted availability and account/service terms

## Compatibility

VS Code MCP support is the only configuration provided here. The
`.vscode/mcp.json` entry is not started automatically.

## Revocation

Stop the server in VS Code and remove or disable the project MCP entry. Do not
store an API key in this repository.

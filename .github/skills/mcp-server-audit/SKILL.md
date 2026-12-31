---
name: mcp-server-audit
description: Assess an MCP server's source, permissions, and data flows before any optional connection.
---

# MCP server audit

## Purpose
Assess whether a Model Context Protocol server is suitable for an optional,
least-privileged experiment.

## Scope and inputs
Review the official source, license, release/activity, dependencies,
transport, exposed tools, filesystem access, network destinations, and data
handling.

## Allowed operations
Perform read-only source and documentation review. Describe a disposable
test plan that does not use host credentials or personal files.

## Prohibited operations
Do not launch, install, or connect a server without explicit user request.
Never mount the home directory, SSH files, browser profile, tokens, backups,
or container socket into an untrusted experiment.

## Workflow and validation
Map each tool to the minimum required permission and destination. Treat
unknown access, unclear publisher identity, or a rootless container as
insufficient proof of isolation. Document how to disable and revoke access.

## Expected output and failure handling
Report evidence, unresolved risks, and a no-go result when access or data
flows are unclear. A protocol or container is not itself a security boundary.

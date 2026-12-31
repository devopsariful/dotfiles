# Disposable sandbox

Use a disposable VM for unknown agents, MCP servers, browser automation, and
generated commands. A rootless container is a convenience boundary, not proof
of security isolation.

## Required isolation

- no host `$HOME` mount
- no SSH or credential directory
- no browser profile
- no Docker or Podman socket
- no private backups or machine state
- no host GitHub token
- no unrestricted network access

## Test matrix

1. fresh Linux Mint-compatible VM
2. existing VM state
3. repeated setup
4. interrupted setup
5. missing dependency
6. configuration conflict
7. rollback
8. optional component
9. local override
10. secret exclusion

Ubuntu CI is not a Linux Mint compatibility claim. Record the exact Mint
edition, architecture, VM host, resource limits, commands, result, and
remaining unknowns.

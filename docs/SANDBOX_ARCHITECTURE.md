# Sandbox architecture

## Trust tiers

1. **Persistent user environment**: personal home and credentials; trusted
   applications only.
2. **Repository development**: a clone and disposable test home; no secrets
   are needed for local tests.
3. **Untrusted experiment**: a disposable VM is preferred for unknown agents,
   MCP servers, browser automation, and generated commands.
4. **Remote browser/service**: treat uploaded files and account permissions as
   external data flows; use only after reviewing terms and scopes.

## Isolation rules

Do not mount `$HOME`, `.ssh`, browser profiles, credential stores, Docker/Podman
sockets, or personal backups into an untrusted container or agent. Do not
forward host credentials or grant network access unless the experiment needs
it and the destination is reviewed. A rootless container reduces some risk
but is not equivalent to a disposable VM.

## Implementation status

No sandbox is provisioned by this repository. Podman and Distrobox are
research candidates, not approved security boundaries. RAM/CPU/disk
requirements and Linux Mint behavior remain unmeasured. Test the installer
with a temporary home, as the local test suite does; this does not test
untrusted code isolation.

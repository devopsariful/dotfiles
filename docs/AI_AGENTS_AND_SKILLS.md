# AI agents and skills

## Current implementation

Four repository-scoped Copilot agent profiles are provided: operations
architect, resource researcher, least-privilege reviewer, and Linux Mint
operations guide. Thirteen focused skills cover repository review, safe
dotfiles changes, Mint operations, Actions troubleshooting, backup/restore,
documentation, issue and pull-request handling, MCP auditing, package
selection, release preparation, resource research, and security-check
procedures. These are instructions, not sandboxing or permission controls;
the client and GitHub policy determine available tools.

## Role coverage

The requested roles map to these bounded profiles rather than 15 overlapping
agents: architecture/research; repository and CI operations; security/MCP;
Linux Mint, installation, backup and documentation. Skills describe safe
procedures; they do not implement automated issue/release/browser workflows.
Dependabot is configured to propose weekly updates to GitHub Actions used by
this repository.

## Safe usage

Use read-only repository access by default. Review proposed diffs before
applying them. Require explicit human approval for deletion, releases,
visibility or branch-protection changes, privileged app installs, elevated
commands, personal-file access, and sensitive uploads. Agent prompts cannot
enforce technical access boundaries on their own.

## Remaining limits

No skill provides technical isolation, performs a scanner, or guarantees that
the current Copilot client enforces every instruction. The sandbox, GUI, and
Linux Mint testing described elsewhere remain pending. Dependabot proposes
action updates but does not replace human review.

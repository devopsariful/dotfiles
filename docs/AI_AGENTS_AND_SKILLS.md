# AI agents and skills

## Current implementation

Four repository-scoped Copilot agent profiles are provided: operations
architect, resource researcher, least-privilege reviewer, and Linux Mint
operations guide. Three skills cover repository review, GUI-first Mint
operations, and safe dotfiles changes. These are instructions, not sandboxing
or permission controls; the client and GitHub policy determine available tools.

## Role coverage

The requested roles map to these bounded profiles rather than 15 overlapping
agents: architecture/research; repository and CI operations; security/MCP;
Linux Mint, installation, backup and documentation. Dependabot is configured
to propose weekly updates to GitHub Actions used by this repository. Dedicated
issue, release, license, and browser-automation workflows remain
unimplemented.

## Safe usage

Use read-only repository access by default. Review proposed diffs before
applying them. Require explicit human approval for deletion, releases,
visibility or branch-protection changes, privileged app installs, elevated
commands, personal-file access, and sensitive uploads. Agent prompts cannot
enforce technical access boundaries on their own.

## Skills not yet provided

Issue management, PR review, Actions troubleshooting, resource research,
package selection, MCP auditing, security scans, documentation, backup/restore,
and release management need separately scoped skills before those tasks are
delegated. Dependabot proposes action updates but does not replace a human
review.

# AI agents and skills

## Current implementation

Four repository-scoped Copilot agent profiles are provided: operations
architect, resource researcher, least-privilege reviewer, and Linux Mint
operations guide. The role set is completed by focused repository,
DevOps, dotfiles, MCP, documentation, dependency, release, CI, browser,
backup, and license profiles. Seventeen reusable skills cover repository and
issue work, dotfiles install/validation, Mint operations, Actions
troubleshooting, browser and MCP operations, package and resource research,
documentation, backup/recovery, releases, and security/licensing. These are
instructions, not sandboxing or permission controls; the client and GitHub
policy determine available tools.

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

# Resource comparison

## Current practical baseline

The smallest working base is the Git repository, plain-text configuration,
GitHub's browser interface for this repository, and GitHub Actions when its
action policy allows the workflow. This is a baseline for managing this
project, not a complete personal DevOps toolchain.

| Need | Baseline | Trade-off | Not selected yet |
|---|---|---|---|
| Portable configuration | Text files and local Git clone | Requires user to choose a GUI Git client if desired | GUI client selection |
| Repository review | GitHub browser | Hosted account and service availability | Alternative forge and local GUI client |
| CI acceptance | GitHub Actions | Quotas and repository action policy apply | Self-hosted runner; not needed for this foundation |
| Application install | Linux Mint Software Manager, only when user chooses | Distribution versions and package trust vary | Flatpak/AppImage/upstream package per app |
| AI/MCP | Disabled by default | No AI automation until permissions are designed | Provider, client, server, sandbox |
| API/database/container GUIs | None approved | Avoids duplicative or unverified tools | Bruno, DBeaver, Podman GUI and alternatives |

## Selection outcome

Do not install optional candidates based on this comparison. Complete the
primary-source research and non-programmer usability evaluation for each
workflow first. Any commercial free tier is optional, not a dependency for
essential operation.

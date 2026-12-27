# Resource inventory

This is a scoped starter inventory, not a claim that the requested ecosystem
has been comprehensively researched. The status column is conservative:
`RESEARCH` means not approved for installation or production use.

| Candidate | Category | Provisional classification | Status | Evidence gap / next verification |
|---|---|---|---|---|
| Git | Local version control | Software is available without a hosted quota; exact license/version not recorded here | RESEARCH | Verify official license, current stable release, Mint package and GUI clients |
| GitHub web | Hosted repository management | Hosted service; plan/limits can change | RESEARCH | Verify current plan, account requirements, export and availability |
| GitHub Actions | CI | Hosted service; quota/plan limits can change | RESEARCH | Verify billing, minutes and policy for this repository |
| GitHub Codespaces | Browser IDE | Hosted free tier/limits must be verified | RESEARCH | Verify current quota, account, persistence and export |
| MCP | Integration protocol | Protocol; individual servers have separate license and risk | RESEARCH | Verify current specification and each server independently |
| Podman | Containers | Candidate local/self-hosted software | EXPERIMENTAL | License/release, Mint support, GUI and security boundary unverified |
| Distrobox | Development environment | Candidate local software | EXPERIMENTAL | License/release, GUI complexity and sandbox properties unverified |
| Bruno | API GUI | Candidate desktop application | RESEARCH | Verify license/edition, release, package integrity and offline use |
| DBeaver Community | Database GUI | Candidate community edition | RESEARCH | Verify license/feature boundary, release, telemetry and package source |
| VSCodium | Editor | Candidate open-source distribution | RESEARCH | Verify license/release, extension marketplace, telemetry and package source |
| Continue | AI editor integration | Model/provider costs vary | EXPERIMENTAL | Verify current license, model requirements, telemetry and permissions |
| OpenHands | AI coding agent | Execution-capable agent | EXPERIMENTAL | Verify license, hosting/model costs, sandbox and filesystem/network scope |
| Portainer | Container GUI | Edition/service terms must be distinguished | RESEARCH | Verify Community vs paid features, license, architecture and exposure |
| n8n | Workflow automation | Self-hosting and commercial terms need distinction | RESEARCH | Verify license, usage rights, hosted pricing and update/security model |

No candidate in this table is an approved core installation. See
[resource research](RESOURCE_RESEARCH.md) and
[primary-source leads](REFERENCES.md). A candidate becomes core only after its
evidence record is complete and the GUI/security requirements are met.

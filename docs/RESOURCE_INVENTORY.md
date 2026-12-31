# Resource inventory

This is a scoped starter inventory, not a claim that the requested ecosystem
has been comprehensively researched. GitHub repository licenses and latest
release metadata were refreshed on 2026-12-31 where available. Hosted pricing,
platform support, and security were not fully re-audited. The status column is
conservative:
`RESEARCH` means not approved for installation or production use.

| Candidate | Category | Provisional classification | Status | Evidence gap / next verification |
|---|---|---|---|---|
| Git | Local version control | Software is available without a hosted quota; official `COPYING` file is GPL version 2 only; latest release endpoint returns no release object | RESEARCH | Verify current stable version, Mint package and GUI clients |
| GitHub web | Hosted repository management | Hosted service; plan/limits can change | RESEARCH | Verify current plan, account requirements, export and availability |
| GitHub Copilot Free | AI assistant | Free tier: limited chat/agent usage and 2,000 completions/month on official plan page (checked 2026-12-31) | RESEARCH | Verify eligibility and billing controls; never use as essential dependency |
| GitHub Actions | CI | Public standard runners and self-hosted runners are free; private standard-runner usage draws from plan compute allowances and may be billed after included usage (checked 2026-12-31) | RESEARCH | Verify current billing and repository action policy |
| GitHub Codespaces | Browser IDE | Free tier; quota not re-verified in this refresh | RESEARCH | Verify current quota, account, persistence and export |
| MCP | Integration protocol | Protocol; individual servers have separate license and risk | RESEARCH | Verify current specification and each server independently |
| Podman | Containers | Apache-2.0; latest release API: `v6.2.1` (2026-11-24) | EXPERIMENTAL | Mint support, GUI and sandbox boundary unverified |
| Distrobox | Development environment | GPL-3.0 per GitHub API; `2.0.0` (2026-12-25) | EXPERIMENTAL | CLI-heavy; GUI complexity and isolation unverified |
| Bruno | API GUI | MIT per GitHub API; `v4.4.0` (2026-11-24) | RESEARCH | Verify edition terms, package integrity and offline use |
| DBeaver Community | Database GUI | Apache-2.0 per GitHub API; `26.3.1` (2026-12-20) | RESEARCH | Verify feature boundary, telemetry and package source |
| VSCodium | Editor | MIT per GitHub API; `1.143.17232` (2026-10-28) | RESEARCH | Audit extension marketplace, telemetry and update source |
| Continue | AI editor integration | Apache-2.0 per GitHub API; `v2.0.0-vscode` (2026-06-19); model/provider costs vary | EXPERIMENTAL | Verify current model requirements, telemetry and permissions |
| OpenHands | AI coding agent | MIT per GitHub API; `v1.60.0` (2026-12-24) | EXPERIMENTAL | Verify hosting/model costs and sandbox/filesystem/network scope |
| Portainer | Container GUI | Zlib per GitHub API; `2.45.6` (2026-12-17) | RESEARCH | Distinguish Community vs paid features and assess exposure |
| n8n | Workflow automation | GitHub API license field `NOASSERTION`; `n8n@3.7.9` (2026-12-31) | RESEARCH | Review license text, usage rights, hosted pricing and security |

No candidate in this table is an approved core installation. See
[resource research](RESOURCE_RESEARCH.md) and
[primary-source leads](REFERENCES.md). A candidate becomes core only after its
evidence record is complete and the GUI/security requirements are met.

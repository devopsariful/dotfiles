# Resource research register

Research refreshed: 2026-12-31. This is a cautious starting register, not a
full ecosystem census. Repository license metadata and latest published
release tags/dates below were read from the official GitHub repository API on
2026-12-31. GitHub Copilot plan information and GitHub Actions billing
behavior were checked against their official pages on this date. Pricing,
permissions, platform support, and security fields remain unknown unless
stated.

| Candidate | Category | Pricing class | License / latest stable release (2026-12-31) | GUI/platform | Decision |
|---|---|---|---|---|---|
| Git | Version control | Local software; no hosting quota for local use | Official `COPYING` file is GPL version 2 only; latest release endpoint returned no release | GUI clients separate; Mint not tested | Verify current stable version; optional |
| GitHub Copilot Free | AI coding assistant | FREE TIER / LIMITED: official page lists 2,000 completions monthly and limited chat/agent usage | Hosted product; no repository license applies | Browser/IDE integrations; account required | Optional only; never an essential dependency |
| GitHub Actions | CI service | FREE WITH LIMITATIONS: standard hosted runners in public repositories and self-hosted runners are free; private standard-runner usage draws from included plan compute and can be billed after it is used | Hosted product; no repository license applies | Browser results; account and cloud service required | Requested acceptance gate; monitor quota and policy |
| GitHub Codespaces | Browser IDE | FREE TIER; current quota not re-verified | Hosted product; no repository license applies | Browser and IDE clients; account/cloud required | Convenience only; not core |
| Podman | Container tooling | Candidate local/self-hosted software; hosted-service pricing not applicable to local use | Apache-2.0; `v6.2.1`, 2026-11-24 | GUI is separate; Mint not tested | Experimental pending sandbox and usability review |
| Distrobox | Development environments | Candidate local software | GitHub API: GPL-3.0; `2.0.0`, 2026-12-25 | Primarily CLI; Linux; not GUI-first | Experimental |
| Bruno | API client | Exact current pricing and edition boundary not confirmed | MIT; `v4.4.0`, 2026-11-24 | Desktop GUI candidate; Mint/package integrity unverified | Research further |
| DBeaver Community | Database client | Community edition; exact commercial feature boundary not audited | Apache-2.0; `26.3.1`, 2026-12-20 | Desktop GUI candidate; Mint not tested | Research further |
| VSCodium | Editor | Distribution pricing not audited; extension services may have separate terms | MIT; `1.143.17232`, 2026-10-28 | Desktop GUI; Mint not tested | Optional candidate; audit extensions and update channel |
| Continue | AI coding assistant | Model/API usage may be paid; current plan terms not audited | Apache-2.0; `v2.0.0-vscode`, 2026-06-19 | IDE integration; account/model depends on provider | Experimental; do not assume inference is free |
| OpenHands | AI coding agent | Hosting/model costs and terms not audited | MIT; `v1.60.0`, 2026-12-24 | Hosted/local options; GUI and security scope not fully tested | Not core; evaluate in a disposable sandbox |
| Portainer | Container GUI | Edition/pricing boundaries not audited | Zlib; `2.45.6`, 2026-12-17 | Web UI; Mint deployment not tested | Research further |
| n8n | Workflow automation | Hosted plan has commercial terms; exact current tier not audited | GitHub API reports `NOASSERTION`; `n8n@3.7.9`, 2026-12-31 | Web UI; self-hosting has operational cost | Do not call open-source/always-free without license review |
| Model Context Protocol | Integration protocol | Specification itself is not a hosted quota; individual services vary | GitHub API reports `NOASSERTION`; latest dated release `2026-07-28` | Client/server-dependent | Protocol is not a security boundary |

Before elevating a candidate to CORE, record official project and repository
URLs, license, current stable release/date, pricing and limits, account/API
requirements, cloud dependencies, Mint version/architecture support, GUI and
browser access, resource use, maintenance evidence, security model, lock-in,
alternatives, and a research timestamp. Consult primary sources listed in
[references](REFERENCES.md). `UNKNOWN` means no claim is made. Release tags and
metadata are not a substitute for reviewing each project's license text,
supported architectures, security advisories, and full commercial terms.

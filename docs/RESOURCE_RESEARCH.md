# Initial resource research register

Research date for this register: 2026-12-27. This is a cautious starting
register, not a full ecosystem census. Claims below are limited to the
categories that can be supported without current official-source verification;
unknown fields remain explicit and must be checked before adoption.

| Candidate | Category | Initial status | Pricing/license/version evidence | GUI and platform | Decision |
|---|---|---|---|---|---|
| Git | Version control | Open-source software; local use does not require a hosted account | Exact current version/license not audited here | GUI clients are separate; Linux Mint support expected but not tested here | Optional base capability; verify distro package |
| GitHub | Hosted repository platform | Hosted service; not the only way to store Git repositories | Current plan/quota terms not audited here | Browser access; account required for account operations | Optional collaboration; not an always-free dependency |
| GitHub Actions | CI service | Hosted service; usage and plan limits can change | Current quota/pricing not audited here | Browser workflow results; GitHub account/repository required | Acceptance authority for this repository, not a local runtime dependency |
| Podman | Container tooling | Candidate for local/self-hosted use | Current license/release not audited here | Linux GUI options are separate; Mint compatibility not tested | Experimental until validation and an interface are selected |
| Distrobox | Development environments | Candidate built on container tooling | Current license/release not audited here | Primarily command-line; Linux-specific | Optional/experimental, not GUI-first core |
| Bruno | API client | Candidate desktop API client | Current license, edition terms, and release not audited here | GUI candidate; Linux package support must be verified | Research further before recommendation |
| DBeaver Community | Database client | Candidate community edition | Current license and edition boundaries not audited here | Desktop GUI candidate; Linux packages available per upstream claim, not independently tested here | Research further before recommendation |
| VSCodium | Editor | Candidate open-source desktop editor | Current license/release and extension marketplace terms not audited here | Desktop GUI; Linux builds are an upstream-supported target, not Mint-tested here | Optional; inspect extension telemetry and supply chain |
| Continue | AI coding assistant | Candidate open-source integration; hosted model usage may cost money | Current license, plans, and model dependencies not audited here | Editor integration; GUI available through IDE | Experimental; do not assume model calls are free |
| OpenHands | AI coding agent | Candidate agent platform with execution capabilities | Current license, hosting costs, and release not audited here | UI/cloud and local deployment details need current verification | Not core; sandbox and permissions require security review |
| Model Context Protocol | Integration protocol | Open protocol ecosystem | Specification and implementations have separate licenses and terms | Client/server availability varies | Protocol is not a security boundary; evaluate each server independently |

Before elevating a candidate to CORE, record official project and repository
URLs, license, current stable release/date, pricing and limits, account/API
requirements, cloud dependencies, Mint version/architecture support, GUI and
browser access, resource use, maintenance evidence, security model, lock-in,
alternatives, and a research timestamp. Consult primary sources listed in
[references](REFERENCES.md). `UNKNOWN` means no claim is made.

# Version and platform matrix

Research refreshed: 2026-12-31. A version is recorded only where the
repository contains an explicit pin, an observed test environment, or current
official GitHub release metadata; this is not a full dependency audit.

| Component | Version/reference | Evidence | Status |
|---|---|---|---|
| GitHub Actions runner | `ubuntu-latest` | Workflow configuration | Hosted image is mutable; exact image version not pinned |
| `actions/checkout` | `v7.0.1`, pinned commit `08c6903cd8c0fde910a37f88322edcfb5dd907a8` | Workflow configuration and run history | Immutable pin; pull-request and push runs passed on 2026-12-29 |
| Bash | Runner-provided | `bash -n` passed locally and in the first workflow run | Local version not recorded |
| Python | `python3` from runner/local host | Six offline unit tests passed locally and in first workflow run | Exact version not pinned |
| Linux Mint | Not tested | No target machine details available | Compatibility unknown |
| Optional applications/MCP | None installed | Repository contains candidates only | No version claims |

The older `actions/checkout@v4` reference and commit pin are no longer in the
workflow; they have been replaced by the v7.0.1 immutable pin shown above.
Observed v7 pull-request and push runs passed on 2026-12-29. Earlier startup
failures remain unexplained; do not silently replace an immutable pin with a
mutable tag to work around a repository policy.

# Version and platform matrix

Research date: 2026-12-27. A version is recorded only where the repository
contains an explicit pin or an observed test environment; this is not a full
dependency audit.

| Component | Version/reference | Evidence | Status |
|---|---|---|---|
| GitHub Actions runner | `ubuntu-latest` | Workflow configuration | Hosted image is mutable; exact image version not pinned |
| `actions/checkout` | `v4.2.2`, pinned commit `11bd71901bbe5b1630ceea73d27597364c9af683` | Workflow configuration and run history | Immutable pin; manual run passed on current `main`; latest push run failed before jobs started |
| Bash | Runner-provided | `bash -n` passed locally and in the first workflow run | Local version not recorded |
| Python | `python3` from runner/local host | Six offline unit tests passed locally and in first workflow run | Exact version not pinned |
| Linux Mint | Not tested | No target machine details available | Compatibility unknown |
| Optional applications/MCP | None installed | Repository contains candidates only | No version claims |

The workflow run using `actions/checkout@v4` (mutable major tag) passed before
pinning. It emitted a Node.js 20 deprecation notice. The immutable pin later
passed in a manual dispatch, but push-triggered runs for the current commit
did not reliably start. The reason is unknown; do not silently replace an
immutable pin with a mutable tag to work around a repository policy.

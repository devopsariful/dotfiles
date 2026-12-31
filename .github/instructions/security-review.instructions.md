---
applyTo: "**/*.{sh,yml,yaml,json,toml,md}"
---

# Security review instructions

- Minimize permissions and filesystem/network access.
- Reject secret exposure, absolute home paths, and machine-specific state.
- Preserve dry-run, backup, restore, and reversible behavior.
- Pin external Actions to immutable commit references.
- Require explicit approval for destructive or security-sensitive operations.
- Report findings with severity, evidence, impact, and remediation.

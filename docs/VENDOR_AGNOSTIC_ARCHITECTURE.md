# Vendor-agnostic architecture

## Portability boundaries

Use standard text files and Git for portable configuration. Keep local
overrides, account data, credentials, private notes, and machine-specific
settings outside the repository. Use a browser or any Git-compatible client
for repository operations. Treat GitHub as the current collaboration and CI
host, not the only valid copy of personal data.

## Exit strategy

Maintain an independent local clone and ordinary file backups. Prefer
exportable formats (text, Markdown, Git repositories) and document how to
leave hosted services. Keep model choice, MCP client, editor, package source,
and hosting optional and swappable.

## Free-tier resilience

For each hosted service, document account needs, quotas, billing exposure,
data export, and a self-hosted/local fallback before making it essential.
GitHub Actions is the current requested acceptance authority; its availability
and plan limits remain external dependencies for merge acceptance, not for
local operation.

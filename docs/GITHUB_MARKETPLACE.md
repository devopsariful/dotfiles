# GitHub Marketplace and platform integrations

No Marketplace app is installed or recommended by this repository. Marketplace
listing, open-source source code, or an installation button does not establish
zero cost, least privilege, maintenance, or safe data handling.

Before installing an app, review its official pricing and terms, publisher,
permissions, repository/account scope, data retention, external services,
support, uninstall/revocation process, and alternatives. Prefer GitHub-native
features only when their actual plan and quota are verified. Never grant
organization-wide access for a personal workflow without a clear need.

The only GitHub integration currently implemented is the repository's
read-only validation workflow. Runs using its current immutable action
reference returned `action_required` before jobs started; the exact policy
reason has not been confirmed. See
[validation report](VALIDATION.md).

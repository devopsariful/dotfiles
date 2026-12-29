# GitHub account and organization setup

This is the recommended setup plan, not a record that settings have been
changed.

## What this session could verify

- `devopsariful/dotfiles` is currently a private repository.
- The setup-guide change passed its pull-request Actions check and the push
  check on its merged `main` commit. Earlier runs had startup failures, but
  the latest recorded push and pull-request checks passed.
- This session's GitHub connection returned HTTP 403 when asked for
  organization membership and administrative settings for `cpintlORG`,
  `zsdotcom`, and `zarishhealth`. That is a limit of this session's access;
  it does not establish whether the account owner has access or an
  administrator role.

Do not treat repository privacy as a place for secrets. Keep this repository
safe to make public.

## Phase 1: Secure the personal account

Do this first, on GitHub.com, while signed in as `devopsariful`.

1. Select your profile picture in the upper-right corner, then click
   **Settings**.
2. In the **Access** section, click **Password and authentication**.
3. If two-factor authentication (2FA) is off, choose
   **Enable two-factor authentication** and select an authenticator app
   (the app generates a short sign-in code). GitHub recommends this over
   text messages.
4. Save the recovery codes when GitHub offers them. Keep them private and
   somewhere you can reach if your phone is lost. Do not paste or send them
   to anyone.
5. Before removing or replacing an old sign-in method, confirm the new method
   works. If you already own a security key, you can add it as another method;
   buying one is not required for this setup.
6. Still in **Settings**, review **Sessions**, **Applications** (especially
   authorized applications and installed GitHub Apps), **SSH and GPG keys**,
   and **Developer settings** > **Personal access tokens**. Remove only
   entries you personally recognize as unused. Do not share token values.
7. Leave the dotfiles repository private for now. Review the repository's
   visibility before sharing it; privacy is not a substitute for keeping
   secrets out of the repository.

If GitHub's labels differ, follow the current official
[2FA setup instructions](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication)
and [recovery instructions](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication-recovery-methods).

## Phase 2: Review each organization without changing it

Repeat these steps separately for `cpintlORG`, `zsdotcom`, and
`zarishhealth`.

1. Click your profile picture, then **Organizations**.
2. Click the organization name. If it is not listed, stop; this session
   cannot establish your membership or role.
3. Click **People**. Use **Two-factor authentication** to view the
   organization's **Secure**, **Insecure**, and **Disabled** members.
   Review outside collaborators separately from the **Outside
   collaborators** link.
4. If you do not see **Settings**, stop. You may not have permission to
   change organization policy; do not try another route to bypass it.
5. If you are an owner, open **Settings** > **Actions** > **General** to
   review the current Actions policy. Do not tighten it until an
   administrator has checked every repository workflow. A policy allowing
   only actions made by the organization would block this repository's
   `actions/checkout` step.
6. Record questions for the owner instead of changing settings during this
   review. Different organizations may need different rules.

- **Require 2FA only after review.** An organization owner should first check
  which members and outside collaborators have 2FA. Requiring it can remove
  outside collaborators who do not meet the requirement; other members may
  lose access until they comply. GitHub recommends notifying people at least
  a week before enforcement. Include service accounts and bots in the check.
- **Keep access narrow.** Give people only the repository access their work
  needs. Review outside collaborators and installed GitHub Apps regularly.
- **Protect important default branches after testing.** Prefer pull requests
  and block force-push/deletion for important repositories. Require passing
  checks only after the actual workflow and branch names are confirmed. For a
  one-person repository, do not require a reviewer who does not exist.
- **Limit Actions carefully.** Keep workflow token permissions read-only by
  default and allow only reviewed actions. Test the allow-list with a
  non-critical repository first; a strict setting can stop existing
  workflows.
- **Review security features and cost.** Check which secret scanning,
  dependency, and code scanning features are included in each organization's
  current plan before enabling paid features.
- **Do not install broad-scope Marketplace apps or grant organization-wide
  write access** unless an owner has verified the publisher, requested
  permissions, data use, cost, and revocation path.

Only an organization owner or another role explicitly permitted by GitHub
can change organization settings. For current instructions, consult GitHub's
[organization security settings](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization),
[2FA requirements](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-two-factor-authentication-for-your-organization),
[preparing an organization for 2FA](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-two-factor-authentication-for-your-organization/preparing-to-require-two-factor-authentication-in-your-organization),
[Actions controls](https://docs.github.com/en/organizations/managing-organization-settings/disabling-or-limiting-github-actions-for-your-organization),
and [rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets).

## Changes deliberately not made

No account security setting, organization policy, repository visibility,
branch rule, Marketplace app, or member access was changed. The current
session cannot inspect the organizations' administrator settings, and
enforcing organization-wide policy can affect other people or block work.
Do not make these changes until an authorized owner has reviewed the
organization, plan, members, and recovery impact.

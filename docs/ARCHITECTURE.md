# Architecture and operating boundaries

## Goals

This repository is the source of truth for portable user configuration and
operating guidance, not a Linux installation system. Core workflows must not
depend on a vendor's free quota, a hosted AI model, or a single cloud provider.
Browser and GUI paths are preferred for routine tasks; command-line helpers
remain optional and inspectable.

## Layers

| Layer | Purpose | Persistence and boundary |
|---|---|---|
| Public dotfiles repository | Portable templates, documentation, validation | Version-controlled; no personal state |
| User environment | Optional files the user chooses to copy | `$HOME`; no root or global changes |
| Local/private operational data | Backups, tokens, machine settings, private notes | Outside this repository; use local secure storage |
| Disposable sandbox | Untrusted tools and experiments | Separate disposable VM/container; no host credentials or home mounts |
| Hosted services | Optional collaboration, CI, or AI | Treat quotas, terms, account and availability as changeable |

## Selection policy

Classify resources as always free/open source, free and self-hostable,
free-tier/limited, trial, or paid/optional. A free tier is never the baseline
for an essential capability. Prefer standard formats and exportable data.
Select one tool per primary need unless a documented trade-off justifies
overlap. Verify license, pricing, current release, support, and platform from
official sources before promoting a resource to the recommended stack.

## Change lifecycle

Changes should be proposed through GitHub and reviewed. The intended acceptance authority is a passing GitHub Actions workflow. A
read-only workflow exists, and its latest manual run passed on the current
`main` commit. The latest push-triggered run failed before any job began, so
push and pull-request acceptance remain unconfirmed. Offline tests are
available locally; they are not a substitute for Actions, Linux Mint
compatibility testing, or manual security review. Do not report unexecuted checks as passing.

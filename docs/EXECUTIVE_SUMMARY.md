# Executive summary

## Purpose

Establish a portable, GUI-first personal operations environment for
`devopsariful`, with Linux Mint as the intended desktop and this repository as
the source of truth for portable user configuration. This is not a system
installer or a promise that every resource is free, secure, or compatible.

## Current implementation

The initial repository foundation provides user-level example configurations,
a dry-run installer with backup and restore, repository instructions and four
Copilot agent profiles, three focused skills, offline tests, and a read-only
GitHub Actions workflow. No application is installed or activated by default.

## Decisions

- Essential operation must not depend on hosted free quotas or paid models.
- Personal data, secrets, machine state, and operational backups stay out of
  this repository.
- MCP servers and agents are disabled by default and must be reviewed before
  connection.
- GUI/browser workflows are preferred; no GUI tool has yet been approved as
  the universal desktop client.
- GitHub Actions is the intended acceptance authority. A manual run on the
  current `main` commit passed, but the latest push-triggered run failed
  before a job began. Push and pull-request acceptance are not established;
  see [validation](VALIDATION.md).

## Not complete

The resource inventory is deliberately preliminary. Full primary-source
pricing, license, version, maintenance, resource-use, Linux Mint, and security
audits remain open. No physical Linux Mint deployment, VM sandbox, GUI
application catalog, or complete independent final audit has been performed.
The current GitHub session also cannot read the membership or administrative
settings for the named organizations; this is a session-permission limit, not
evidence about the user's own access.

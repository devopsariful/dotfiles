# Implementation checklist

## Implemented in the initial foundation

- [x] Portable, user-level example configurations
- [x] Dry-run and component selection
- [x] Backup before replacing differing managed files
- [x] Restore helper restricted to known paths
- [x] Temporary-home installer tests
- [x] Read-only GitHub Actions workflow
- [x] Initial Copilot instructions, agent profiles, and skills
- [x] Security and research gaps disclosed
- [x] Restore refuses symlinked config paths, previews changes, and saves an
      undo backup; verified with temporary-home tests

## Open acceptance work

- [x] Confirm push- and pull-request-triggered Actions runs start and pass
      with the immutable checkout reference (observed on 2026-12-29)
- [ ] Keep checking Actions results for each future pull request and main push
- [ ] Complete the resource survey and primary-source license/pricing audit
- [ ] Audit the repository license and choose one with owner authorization
- [ ] Inspect and test a real Linux Mint target without collecting personal data
- [ ] Select and verify GUI-first applications
- [ ] Implement a tested disposable sandbox design
- [ ] Complete AI/MCP integrations and role/skill coverage
- [ ] Review personal account 2FA and recovery settings
- [ ] Confirm the user's admin role and review impact before changing any
      settings for `cpintlORG`, `zsdotcom`, or `zarishhealth`
- [ ] Test fresh, existing, interrupted, offline, and restore scenarios on Mint
- [ ] Complete independent final audit and unresolved-findings report

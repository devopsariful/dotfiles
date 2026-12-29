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

## Open acceptance work

- [ ] Confirm push- and pull-request-triggered Actions runs start and pass
      with the immutable checkout reference; the manual run passed, but the
      latest push run did not start a job
- [ ] Determine why earlier push runs returned `action_required` and the
      latest push run returned `startup_failure`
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

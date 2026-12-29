# Repository-wide instructions

- Keep changes portable, user-level, opt-in, and narrowly scoped.
- Never add secrets, personal data, host-specific settings, or absolute home
  paths. Treat ignored local files as private, not as suitable repository
  content.
- Never modify `/etc`, services, boot settings, system packages, or other
  machine-wide state.
- Do not install software or activate a configuration without an explicit
  user request. Prefer documented GUI workflows for routine use.
- Prefer always-free, self-hostable tools for essential functionality.
  Clearly label hosted free plans as limited/free-tier and verify claims from
  current official sources.
- Keep AI, MCP, browser automation, and shell access least-privileged and
  sandboxed. Never grant unrestricted filesystem or GitHub write access by
  default.
- Preserve existing user files; provide dry-run, backup, and restore behavior
  for any helper that changes files.
- Run the focused tests and validation workflow for changes. Never report a
  check as passing without actual evidence.
- For questions about software libraries or APIs, use the project's declared
  version when available and consult Context7 only when the user has started
  that optional server. Context7 is an external documentation source, not a
  guarantee of correctness or a software update mechanism. Never send private
  data or secrets to it.

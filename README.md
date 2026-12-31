# Devopsariful Dotfiles

This is the home for **portable, optional settings and simple guides** for
your personal computer and GitHub work. You can read and use the guides
without writing code. Nothing here is a computer-wide installer.

## Start here

1. Browse the files on GitHub. Start with this page and the
   [plain-language guide to using GitHub](docs/GUI_QUICK_START.md).
2. Read [what the setup can and cannot do](docs/INSTALLATION.md) before
   installing an example setting.
3. Use the browser steps below to suggest a change. The automatic check must
   pass before you merge it.

You do **not** need to install an app, connect an AI service, or use the
terminal just to read this repository.

## What is in this repository

| Place | What it contains |
|---|---|
| `.github/` | Instructions and small helper guides for Copilot and GitHub Actions |
| `.vscode/` | Optional Context7 documentation lookup for Visual Studio Code |
| `configs/` | Two example settings that are not turned on automatically |
| `docs/` | Setup, safety, backup, research, and troubleshooting guides |
| `scripts/` | Bootstrap, install, backup, restore, and offline validation helpers |
| `prompts/` | Fifteen task-specific prompts for the documented agent roles |
| `mcp/`, `browser/`, `sandbox/`, `security/` | Optional integration boundaries and admission rules |
| `packages/`, `templates/` | Non-installing package candidates and private local templates |
| `tests/` | Automatic checks that use temporary test folders |

## What the settings do

The optional helper copies example files to a dedicated folder in your
personal home folder. It does not install programs, ask for administrator
access, change system-wide settings, or turn the examples on for you.

The examples are deliberately small:

- The Bash example shows two optional shortcut definitions in a separate
  file. It is **not** automatically loaded when you open a terminal.
- The Git example shows a preference for new Git projects. It is **not**
  automatically applied to new or existing projects.

For the optional install and restore steps, including a preview and undo
backup, see the [installation guide](docs/INSTALLATION.md) and
[backup guide](docs/BACKUP_AND_RECOVERY.md). Do not use the restore helper
with personal folders or backups from another tool.

## Make a change using GitHub in your browser

The lasting version belongs on the `main` branch (the approved copy of the
repository). To check a change before it reaches `main`, GitHub uses a
temporary proposal branch and a pull request (a page that shows the proposed
changes). Merged proposal branches are set to be deleted automatically.

1. Open this repository on GitHub and sign in.
2. Open the file you want to change. Select the **pencil** or **Edit** button.
3. Choose **Create a new branch for this commit and start a pull request**.
   This keeps the proposal separate while GitHub checks it.
4. Open the pull request and wait for **User-level safety and tests** to say
   **Success**. If it says **Failure**, leave the pull request unmerged.
5. Review the **Files changed** tab. If the change and check are correct,
   select **Merge pull request**, then confirm the merge.
6. GitHub keeps the merged result on `main` and automatically removes the
   temporary proposal branch.

There is **no automatic merging or automatic pull-request closing/deletion**.
The checks report results; a person decides whether to merge. The repository's
branch-protection settings could not be verified by this session, so an owner
should follow the next section if GitHub does not block a merge with failed
checks.

## Ask GitHub to protect `main`

The repository is set up to run checks, but the settings that make GitHub
*require* the checks before merging are managed separately from these files.
If you are the repository owner:

1. Open the repository on GitHub and select **Settings**.
2. In the left menu, open **Rules** and then **Rulesets**. If that option is
   missing, your plan or access may not include it; do not change repository
   visibility just to make the menu appear.
3. Select **New ruleset** and create a **Branch ruleset** for the branch
   named `main`. Set it to **Active**.
4. Require changes to arrive through a pull request. Require the check named
   **User-level safety and tests** to pass. Block force-pushes and deletion
   of `main`.
5. Save the ruleset. Open a small test pull request and confirm that GitHub
   shows the check as required before merging.

Do not require another person's review unless an available reviewer can
actually provide it. See GitHub's official
[ruleset guide](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets).

## Automatic checking and updates

- **Validation:** GitHub Actions checks pull requests aimed at `main` and
  updates pushed to `main`. It checks shell-file syntax and runs the
  temporary-folder tests. Its permission is read-only.
- **Action updates:** Dependabot is configured to look weekly for updates to
  GitHub Actions used by this repository. It can open a proposal; review its
  changes and passing checks yourself. It does not auto-merge changes, update
  programs on your computer, or guarantee that every external tool is current.
- **Cleaning up:** GitHub is currently set to remove a proposal branch after
  its pull request is merged. This does not delete the pull request record or
  its changes from `main`.

## Optional Context7 documentation lookup

Context7 can give a compatible coding assistant current documentation for a
named software library. MCP (Model Context Protocol) is the connection method
used here; it does not grant access to your computer files. This repository
includes an optional Visual Studio Code connection in `.vscode/mcp.json`; it
is not started automatically, and it does not install software.

To try it, open this repository in Visual Studio Code, open
`.vscode/mcp.json`, and choose **Start** above the `context7` server. In
Copilot Chat, choose **Agent** and ask for the documentation for a specific
library and version—for example, “Check the official instructions for the
version of this library used in this project.” If Context7 asks you to sign
in or provide a key, do that only through its official site and keep the key
private.

**Privacy:** Context7 is an outside hosted service. Only send ordinary
software/library questions; never send passwords, personal information,
private files, or confidential project details. Context7 helps retrieve
documentation; it does **not** upgrade software or guarantee that every
answer is correct. If it is unavailable, skip it—the repository's essential
use does not depend on it. See the [MCP guide](docs/MCP_ECOSYSTEM.md).

## What is not set up yet

- The example settings have not been tested on a physical Linux Mint
  computer. Compatibility is not yet confirmed.
- This repository does not install graphical apps or provide a full computer
  backup.
- No complete review of every resource's price, license, privacy, and
  maintenance has been finished.
- Context7 is optional; no other MCP server is configured.
- The repository has no reuse license yet. Do not assume that others have
  permission to redistribute its files.
- GitHub account and organization settings are not changed by this repository.
  See the [account and organization guide](docs/GITHUB_ACCOUNT_AND_ORGANIZATION_SETUP.md).

## Safety rules

Never put passwords, access keys, private files, recovery codes, computer
details, or confidential work information in this repository. It is private
at present, but every committed file should still be safe to share publicly.
The ignore list helps prevent mistakes; it is not a security scanner.

## More help

- [Quick start for browser and visual workflows](docs/GUI_QUICK_START.md)
- [Install and restore optional examples](docs/INSTALLATION.md)
- [Back up and undo changes](docs/BACKUP_AND_RECOVERY.md)
- [Security and privacy guide](docs/SECURITY.md)
- [Current project status](docs/EXECUTIVE_SUMMARY.md)
- [Open work checklist](docs/CHECKLIST.md)

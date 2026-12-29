# GUI operations guide

## Review a change in GitHub

1. Open the repository in a browser and select the file you want to review.
2. For small edits, choose the browser's edit control; otherwise use a
   graphical Git client and a local editor.
3. Review the complete diff, including ignored/local files that must not be
   staged.
4. Open a pull request when working on a branch. Read the **Checks** status
   and inspect failures before merging.

Use a temporary proposal branch and pull request for changes. The
`User-level safety and tests` check runs for pull requests to `main` and
updates pushed to `main`. A person must review and merge; checks do not merge
automatically. GitHub is configured to delete proposal branches after merge.
Whether GitHub is set to require this check before merge has not been verified.
See the [README instructions](../README.md#ask-github-to-protect-main).

## Run the optional configuration helper

The installer is a terminal-only optional helper; a non-programmer can use a
GUI terminal to open the clone's folder and run the exact commands in
[Installation](INSTALLATION.md). Read the dry-run output before the install.
There is no GUI installer.

## Backups and recovery

Use the file manager or a trusted backup application to back up important
personal data. This repository's restore helper covers only files the
installer placed in its dedicated configuration directory; it is not a full
system or personal-data backup.

## Pending GUI coverage

No tested graphical Git, API, database, container, workflow, monitoring, or
backup application has been selected. Consult [tool candidates](IDE_AND_GUI_TOOLS.md)
before installing an optional tool.

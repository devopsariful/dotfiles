#!/usr/bin/env bash
set -euo pipefail

if (($# != 1)); then
  echo "Usage: restore.sh BACKUP_DIRECTORY" >&2
  exit 2
fi

home=$(cd -- "${HOME:?HOME must be set}" && pwd -P)
backup_root="$home/.local/state/devopsariful-dotfiles/backups"
for directory in \
  "$home/.local" "$home/.local/state" \
  "$home/.local/state/devopsariful-dotfiles" "$backup_root"; do
  if [[ -L "$directory" ]]; then
    echo "Refusing to use symlinked directory: $directory" >&2
    exit 1
  fi
done
backup_dir=$(cd -- "$1" && pwd -P)
expected_root=$(cd -- "$backup_root" 2>/dev/null && pwd -P) || {
  echo "No dotfiles backup directory exists under $backup_root" >&2
  exit 1
}

case "$backup_dir/" in
  "$expected_root"/*/) ;;
  *) echo "Backup must be inside $expected_root" >&2; exit 1 ;;
esac

manifest="$backup_dir/manifest.tsv"
[[ -f "$manifest" ]] || { echo "Missing backup manifest: $manifest" >&2; exit 1; }

while IFS=$'\t' read -r status relative; do
  case "$relative" in
    .config/devopsariful/shell/bashrc|.config/devopsariful/git/config) ;;
    *)
    echo "Refusing unsafe manifest path: $relative" >&2
    exit 1
    ;;
  esac
  target="$home/$relative"
  case "$status" in
    present)
      saved="$backup_dir/files/$relative"
      [[ -f "$saved" ]] || { echo "Missing backed-up file: $saved" >&2; exit 1; }
      mkdir -p -- "$(dirname -- "$target")"
      cp -a -- "$saved" "$target.restore.$$"
      mv -f -- "$target.restore.$$" "$target"
      ;;
    absent) rm -f -- "$target" ;;
    *) echo "Invalid backup manifest entry: $status" >&2; exit 1 ;;
  esac
done < "$manifest"

echo "Restored configuration files from $backup_dir"

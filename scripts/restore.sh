#!/usr/bin/env bash
set -euo pipefail

dry_run=false
if (($# == 2)) && [[ "$1" == "--dry-run" ]]; then
  dry_run=true
  shift
fi

if (($# != 1)); then
  echo "Usage: restore.sh [--dry-run] BACKUP_DIRECTORY" >&2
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

statuses=()
relatives=()
while IFS=$'\t' read -r status relative; do
  case "$relative" in
    .config/devopsariful/shell/bashrc|.config/devopsariful/git/config|.config/devopsariful/local/bashrc.local.example|.config/devopsariful/local/gitconfig.local.example) ;;
    *)
    echo "Refusing unsafe manifest path: $relative" >&2
    exit 1
    ;;
  esac

  case "$status" in
    present)
      saved="$backup_dir/files/$relative"
      [[ -f "$saved" && ! -L "$saved" ]] || {
        echo "Missing or unsafe backed-up file: $saved" >&2
        exit 1
      }
      ;;
    absent) ;;
    *) echo "Invalid backup manifest entry: $status" >&2; exit 1 ;;
  esac

  target="$home/$relative"
  target_directory=$(dirname -- "$target")
  for directory in \
    "$home/.config" "$home/.config/devopsariful" "$target_directory"; do
    if [[ -L "$directory" ]]; then
      echo "Refusing to use symlinked configuration directory: $directory" >&2
      exit 1
    fi
  done
  if [[ -L "$target" ]]; then
    echo "Refusing to replace symlink: $target" >&2
    exit 1
  fi
  if [[ -e "$target" && ! -f "$target" ]]; then
    echo "Refusing to replace non-file target: $target" >&2
    exit 1
  fi

  statuses+=("$status")
  relatives+=("$relative")
done < "$manifest"

if [[ "$dry_run" == true ]]; then
  for i in "${!relatives[@]}"; do
    target="$home/${relatives[$i]}"
    case "${statuses[$i]}" in
      present) echo "Would restore: $target" ;;
      absent) echo "Would remove: $target" ;;
    esac
  done
  exit 0
fi

rollback_dir="$backup_root/$(date -u +%Y%m%dT%H%M%SZ)-restore-$$"
if [[ -e "$rollback_dir" || -L "$rollback_dir" ]]; then
  echo "Refusing to overwrite existing rollback backup: $rollback_dir" >&2
  exit 1
fi
mkdir -p -- "$rollback_dir/files"
rollback_manifest="$rollback_dir/manifest.tsv"
: > "$rollback_manifest"

for i in "${!relatives[@]}"; do
  relative=${relatives[$i]}
  target="$home/$relative"
  if [[ -f "$target" ]]; then
    mkdir -p -- "$rollback_dir/files/$(dirname -- "$relative")"
    cp -a -- "$target" "$rollback_dir/files/$relative"
    printf 'present\t%s\n' "$relative" >> "$rollback_manifest"
  else
    printf 'absent\t%s\n' "$relative" >> "$rollback_manifest"
  fi
done

for i in "${!relatives[@]}"; do
  status=${statuses[$i]}
  relative=${relatives[$i]}
  target="$home/$relative"
  case "$status" in
    present)
      saved="$backup_dir/files/$relative"
      mkdir -p -- "$(dirname -- "$target")"
      cp -a -- "$saved" "$target.restore.$$"
      mv -f -- "$target.restore.$$" "$target"
      ;;
    absent) rm -f -- "$target" ;;
  esac
done

echo "Restored configuration files from $backup_dir"
echo "Pre-restore backup for undo: $rollback_dir"

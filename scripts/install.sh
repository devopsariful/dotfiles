#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: install.sh [--dry-run] [--interactive] [--unattended]
                  [--component shell|git|local|all] [--log FILE]
                  [--version]

Copies reviewed examples into ~/.config/devopsariful/. It does not activate
them, install applications, or modify system-wide settings.
USAGE
}

dry_run=false
component=all
interactive=false
log_file=""
while (($#)); do
  case "$1" in
    --dry-run) dry_run=true ;;
    --interactive) interactive=true ;;
    --unattended) interactive=false ;;
    --log)
      (($# >= 2)) || { echo "Missing value for --log" >&2; exit 2; }
      log_file=$2
      shift
      ;;
    --version) cat "$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)/VERSION"; exit 0 ;;
    --component)
      (($# >= 2)) || { echo "Missing value for --component" >&2; exit 2; }
      component=$2
      shift
      ;;
    --help|-h) usage; exit 0 ;;
    *) echo "Unknown argument: $1" >&2; usage >&2; exit 2 ;;
  esac
  shift
done

case "$component" in
  all) components=(shell git) ;;
  shell|git|local) components=("$component") ;;
  *) echo "Unknown component: $component" >&2; usage >&2; exit 2 ;;
esac

repo_root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
home_root=$(cd -- "${HOME:?HOME must be set}" && pwd -P)
for dependency in bash cmp cp date mkdir mv mv rm; do
  command -v "$dependency" >/dev/null 2>&1 || {
    echo "Missing required dependency: $dependency" >&2
    exit 1
  }
done
version=$(cat -- "$repo_root/VERSION")
echo "Dotfiles $version"
if [[ -n "$log_file" ]]; then
  if [[ -L "$log_file" ]]; then
    echo "Refusing to write log through a symlink: $log_file" >&2
    exit 1
  fi
  mkdir -p -- "$(dirname -- "$log_file")"
  : >> "$log_file"
  log_file=$(cd -- "$(dirname -- "$log_file")" && pwd -P)/$(basename -- "$log_file")
  printf 'Dotfiles %s install started at %s\n' "$version" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$log_file"
fi
config_root="$home_root/.config/devopsariful"
state_root="$home_root/.local/state/devopsariful-dotfiles/backups"
for directory in \
  "$home_root/.config" "$config_root" "$config_root/shell" "$config_root/git" \
  "$home_root/.local" "$home_root/.local/state" \
  "$home_root/.local/state/devopsariful-dotfiles" "$state_root"; do
  if [[ -L "$directory" ]]; then
    echo "Refusing to use symlinked directory: $directory" >&2
    exit 1
  fi
done
targets=()
sources=()
changes_needed=false
for name in "${components[@]}"; do
  case "$name" in
    shell) targets+=("$config_root/shell/bashrc"); sources+=("$repo_root/configs/shell/bashrc") ;;
    git) targets+=("$config_root/git/config"); sources+=("$repo_root/configs/git/config") ;;
    local)
      targets+=("$config_root/local/bashrc.local.example" "$config_root/local/gitconfig.local.example")
      sources+=("$repo_root/templates/bashrc.local.example" "$repo_root/templates/gitconfig.local.example")
      ;;
  esac
done

for i in "${!targets[@]}"; do
  target=${targets[$i]}
  source=${sources[$i]}
  if [[ ! -f "$source" ]]; then
    echo "Missing source configuration: $source" >&2
    exit 1
  fi
  if [[ -L "$target" ]]; then
    echo "Refusing to replace symlink: $target" >&2
    exit 1
  fi
  if [[ -e "$target" && ! -f "$target" ]]; then
    echo "Refusing to replace non-file target: $target" >&2
    exit 1
  fi
  if [[ -f "$target" ]] && cmp -s -- "$source" "$target"; then
    echo "Already current: $target"
  elif [[ "$dry_run" == true ]]; then
    echo "Would back up existing file if needed and install: $target"
  else
    changes_needed=true
    echo "Will install: $target"
  fi
done

[[ "$dry_run" == true ]] && exit 0
if [[ "$changes_needed" == false ]]; then
  echo "No changes needed."
  [[ -z "$log_file" ]] || printf 'No changes needed.\n' >> "$log_file"
  exit 0
fi
if [[ "$interactive" == true ]]; then
  read -r -p "Apply the reviewed configuration changes? [y/N] " reply
  case "$reply" in
    y|Y|yes|YES) ;;
    *) echo "Cancelled; no changes applied."; exit 0 ;;
  esac
fi

backup_dir="$state_root/$(date -u +%Y%m%dT%H%M%SZ)-$$"
mkdir -p -- "$backup_dir/files" "$config_root"
manifest="$backup_dir/manifest.tsv"
: > "$manifest"
[[ -z "$log_file" ]] || printf 'Backup: %s\n' "$backup_dir" >> "$log_file"

for i in "${!targets[@]}"; do
  target=${targets[$i]}
  source=${sources[$i]}
  relative=${target#"$home_root"/}
  if [[ -f "$target" ]] && cmp -s -- "$source" "$target"; then
    continue
  fi
  if [[ -e "$target" || -L "$target" ]]; then
    mkdir -p -- "$backup_dir/files/$(dirname -- "$relative")"
    cp -a -- "$target" "$backup_dir/files/$relative"
    printf 'present\t%s\n' "$relative" >> "$manifest"
  else
    printf 'absent\t%s\n' "$relative" >> "$manifest"
  fi
  mkdir -p -- "$(dirname -- "$target")"
  temporary="$target.tmp.$$"
  cp -- "$source" "$temporary"
  chmod 0644 "$temporary"
  mv -f -- "$temporary" "$target"
  echo "Installed: $target"
  [[ -z "$log_file" ]] || printf 'Installed: %s\n' "$target" >> "$log_file"
done

echo "Backup and rollback manifest: $backup_dir"
echo "Restore with: $repo_root/scripts/restore.sh '$backup_dir'"
[[ -z "$log_file" ]] || printf 'Restore with: %s/scripts/restore.sh %q\n' "$repo_root" "$backup_dir" >> "$log_file"

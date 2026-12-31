#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: backup.sh [--dry-run]

Lists managed dotfiles and whether a local copy differs from the repository
example. It does not create a full computer backup.
USAGE
}

dry_run=false
while (($#)); do
  case "$1" in
    --dry-run) dry_run=true ;;
    --help|-h) usage; exit 0 ;;
    *) echo "Unknown argument: $1" >&2; usage >&2; exit 2 ;;
  esac
  shift
done

repo_root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
home_root=$(cd -- "${HOME:?HOME must be set}" && pwd -P)
pairs=(
  "$repo_root/configs/shell/bashrc|$home_root/.config/devopsariful/shell/bashrc"
  "$repo_root/configs/git/config|$home_root/.config/devopsariful/git/config"
  "$repo_root/templates/bashrc.local.example|$home_root/.config/devopsariful/local/bashrc.local.example"
  "$repo_root/templates/gitconfig.local.example|$home_root/.config/devopsariful/local/gitconfig.local.example"
)

for pair in "${pairs[@]}"; do
  source=${pair%%|*}
  target=${pair#*|}
  if [[ -L "$target" ]]; then
    echo "UNSAFE symlink: $target"
  elif [[ ! -e "$target" ]]; then
    echo "ABSENT: $target"
  elif cmp -s -- "$source" "$target"; then
    echo "CURRENT: $target"
  else
    echo "DIFFERENT: $target"
  fi
done

[[ "$dry_run" == false ]] || echo "Dry-run complete; no files copied."

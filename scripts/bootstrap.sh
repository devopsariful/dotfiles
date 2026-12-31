#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: bootstrap.sh [--dry-run] [--interactive] [--component shell|git|local|all]

Runs the repository's user-level dotfiles bootstrap. This wrapper installs no
packages and makes no machine-wide or elevated changes.
USAGE
}

repo_root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
args=()
while (($#)); do
  case "$1" in
    --dry-run|--interactive|--unattended) args+=("$1") ;;
    --component)
      (($# >= 2)) || { echo "Missing value for --component" >&2; usage >&2; exit 2; }
      args+=("$1" "$2")
      shift
      ;;
    --help|-h) usage; exit 0 ;;
    *) echo "Unknown argument: $1" >&2; usage >&2; exit 2 ;;
  esac
  shift
done

printf 'Preflight: HOME=%s\\n' "${HOME:?HOME must be set}"
exec bash "$repo_root/scripts/install.sh" "${args[@]}"

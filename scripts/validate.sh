#!/usr/bin/env bash
set -euo pipefail

repo_root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)

bash -n "$repo_root/scripts/install.sh" "$repo_root/scripts/restore.sh" \
  "$repo_root/scripts/bootstrap.sh"
python3 -m unittest discover -s "$repo_root/tests" -v
git -C "$repo_root" diff --check

find "$repo_root" -type f -name '*.json' -print0 | while IFS= read -r -d '' file; do
  python3 -m json.tool "$file" >/dev/null
done

echo "Offline repository validation passed."

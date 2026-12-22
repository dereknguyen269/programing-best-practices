#!/usr/bin/env bash
# From the target project: /path/to/checkout/scripts/setup-kb.sh [installer flags]
# Standalone invocation clones the whole repository, not a single installer file.
set -euo pipefail
ROOT="$(pwd)"
PYTHON="$(command -v python3 || command -v python)"
SOURCE="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
if [[ ! -f "$SOURCE/install-skill.py" || ! -d "$SOURCE/../skills/best-practices" ]]; then
  TMP_DIR="$(mktemp -d)"
  trap 'rm -rf -- "$TMP_DIR"' EXIT
  git clone --depth 1 https://github.com/dereknguyen269/programing-best-practices.git "$TMP_DIR/repo"
  SOURCE="$TMP_DIR/repo/scripts"
fi
if [[ $# -eq 0 ]]; then
  set -- --mode all
fi
"$PYTHON" "$SOURCE/install-skill.py" "$ROOT" "$@"

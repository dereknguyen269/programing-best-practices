#!/usr/bin/env bash
# Rebuild the deterministic index; crawling is opt-in.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON="$(command -v python3 || command -v python)"
"$PYTHON" "$ROOT/scripts/generate_catalog.py"
if [[ $# -gt 0 && "$1" != "--skip-crawl" ]]; then
  "$PYTHON" "$ROOT/scripts/crawler/crawl.py" --update "$@"
fi
echo "Index refreshed. Reinstall into your project with scripts/install-skill.py --force."

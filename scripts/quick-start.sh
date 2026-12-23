#!/usr/bin/env bash
# Search works immediately without pip. Full/limited crawl is explicit.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON="$(command -v python3 || command -v python)"
case "${1:-}" in
  ""|--minimal) "$PYTHON" "$ROOT/skills/best-practices/scripts/search.py" "python style guide" --recommend ;;
  --full) shift; "$PYTHON" "$ROOT/scripts/crawler/crawl.py" "$@" ;;
  *) "$PYTHON" "$ROOT/scripts/crawler/crawl.py" "$@" ;;
esac

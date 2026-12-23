#!/usr/bin/env python3
"""Rebuild the versioned curated index in a repository checkout."""
from pathlib import Path
import subprocess
import sys

if __name__ == '__main__':
    for parent in Path(__file__).resolve().parents:
        script=parent/'scripts/generate_catalog.py'
        if script.is_file():
            raise SystemExit(subprocess.call([sys.executable,str(script)]))
    raise SystemExit('Run scripts/generate_catalog.py from the source repository; installed skills already contain an index.')

"""Counts the words of the file named on the command line."""

import sys
from pathlib import Path

path = Path(sys.argv[1])
if not path.exists():
    print(f"there is no file {path}", file=sys.stderr)
    sys.exit(1)
print(len(path.read_text(encoding="utf-8").split()))

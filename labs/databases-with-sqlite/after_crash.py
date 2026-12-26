"""Lets a program stop in the middle of saving, and looks at what is left."""

import json
import subprocess
import sys
from contextlib import closing
from pathlib import Path

from library_db import open_library

for kind in ["json", "database"]:
    done = subprocess.run([sys.executable, "crash.py", kind])
    print(f"saving to {kind} stopped with exit code {done.returncode}")

text = Path("catalog.json").read_text(encoding="utf-8")
print("the JSON file ends with", repr(text[-12:]))
try:
    json.loads(text)
except json.JSONDecodeError:
    print("the JSON file cannot be read")

with closing(open_library()) as db:
    count = db.execute("SELECT COUNT(*) FROM books WHERE status = 'lost'").fetchone()[0]
    print("books marked as lost in the database:", count)
    print(
        "the database checks itself:", db.execute("PRAGMA integrity_check").fetchone()
    )

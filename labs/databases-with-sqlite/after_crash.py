"""Lets a program stop in the middle of saving, and looks at what is left."""

import json
import shutil
import subprocess
import sys
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

from library_db import open_library
from move_catalog import move

with TemporaryDirectory() as folder:
    catalog = Path(folder, "catalog.json")
    library = Path(folder, "library.db")
    shutil.copy("catalog.json", catalog)
    with closing(open_library(library)) as db:
        move(json.loads(catalog.read_text(encoding="utf-8")), db)

    for file in [catalog, library]:
        done = subprocess.run([sys.executable, "crash.py", file])
        print(f"saving {file.name} stopped with exit code {done.returncode}")

    text = catalog.read_text(encoding="utf-8")
    print("the JSON file ends with", repr(text[-12:]))
    try:
        json.loads(text)
    except json.JSONDecodeError:
        print("the JSON file cannot be read")

    with closing(open_library(library)) as db:
        lost = "SELECT COUNT(*) FROM books WHERE status = 'lost'"
        print("books marked as lost:", db.execute(lost).fetchone()[0])
        print("the check:", db.execute("PRAGMA integrity_check").fetchone())

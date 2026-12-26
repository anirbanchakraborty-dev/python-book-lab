"""Stops in the middle of saving a file, as if the power had failed."""

import json
import os
import sys
from pathlib import Path

from library_db import open_library

file = Path(sys.argv[1])
if file.suffix == ".json":
    data = json.loads(file.read_text(encoding="utf-8"))
    data["books"][2]["status"] = "lost"
    text = json.dumps(data, indent=2)
    with open(file, "w", encoding="utf-8") as opened:
        opened.write(text[: len(text) // 2])
        opened.flush()
        os._exit(1)  # ends at once, without closing anything

db = open_library(file)
db.execute("UPDATE books SET status = 'lost'")
os._exit(1)

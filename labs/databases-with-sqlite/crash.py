"""Stops in the middle of saving, as if the power had failed."""

import json
import os
import sys
from pathlib import Path

from library_db import open_library

if sys.argv[1] == "json":
    data = json.loads(Path("catalog.json").read_text(encoding="utf-8"))
    data["books"][2]["status"] = "lost"
    text = json.dumps(data, indent=2)
    with open("catalog.json", "w", encoding="utf-8") as file:
        file.write(text[: len(text) // 2])
        file.flush()
        os._exit(1)  # ends at once, without closing anything

db = open_library()
db.execute("UPDATE books SET status = 'lost'")
os._exit(1)

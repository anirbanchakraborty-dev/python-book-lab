"""Says which folder it would sort, as its environment tells it."""

import os

print("sorting", os.environ.get("SORT_FOLDER", "downloads"))

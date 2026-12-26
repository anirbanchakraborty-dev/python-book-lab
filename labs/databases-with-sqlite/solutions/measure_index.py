"""Measures what an index saves when asking, and what it costs when adding."""

import sqlite3
import sys
from contextlib import closing
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from counting import count_steps  # noqa: E402
from tables import show  # noqa: E402

ASK = "SELECT day FROM visits WHERE person = ?"
ADD = "INSERT INTO visits VALUES (?, ?)"


def make(size, index):
    """Return a table of visits in memory, with or without an index."""
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE visits (person INTEGER, day TEXT)")
    if index:
        db.execute("CREATE INDEX by_person ON visits (person)")
    rows = ((number * 7 % size, "2027-03-01") for number in range(size))
    db.executemany(ADD, rows)
    return db


rows = []
for size in [1_000, 10_000, 100_000]:
    row = [f"{size:,}"]
    for index in [False, True]:
        with closing(make(size, index)) as db:
            steps = count_steps(db, ASK, (size // 2,))
            row.append("under 100" if steps < 100 else f"{steps / size:.0f} a row")
    rows.append(row)
show(["rows", "asking, no index", "asking, index"], rows)

with closing(make(1_000, False)) as plain, closing(make(1_000, True)) as indexed:
    values = (500, "2027-03-02")
    more = count_steps(indexed, ADD, values) > count_steps(plain, ADD, values)
    print("adding a row takes more steps with the index:", more)

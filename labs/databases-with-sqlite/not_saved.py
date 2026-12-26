"""Closes a database without a commit, and then does it properly."""

import sqlite3
from contextlib import closing
from pathlib import Path

DATABASE = Path("shopping.db")


def count():
    """Open the file again and count the rows."""
    with closing(sqlite3.connect(DATABASE)) as db:
        return db.execute("SELECT COUNT(*) FROM items").fetchone()[0]


DATABASE.unlink(missing_ok=True)  # a file left by an earlier run
with closing(sqlite3.connect(DATABASE)) as db:
    db.execute("CREATE TABLE items (name TEXT)")
    db.execute("INSERT INTO items VALUES ('bread')")
    print("not saved yet:", db.in_transaction)
print("rows in the file:", count())

with closing(sqlite3.connect(DATABASE)) as db:
    with db:
        db.execute("INSERT INTO items VALUES ('bread')")
    print("not saved yet:", db.in_transaction)
    print("still open after the inner with:", db.execute("SELECT 1").fetchone())
print("rows in the file:", count())

try:
    db.execute("SELECT 1")
except sqlite3.ProgrammingError as error:
    print("after closing:", error)

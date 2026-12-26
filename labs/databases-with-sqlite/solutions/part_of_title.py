"""Finds products by a part of the name that somebody typed."""

import sqlite3
from contextlib import closing

QUERY = r"SELECT name FROM products WHERE name LIKE ? ESCAPE '\' ORDER BY name"
NAMES = ["100% wool", "1000 pins", "O'Hara's tea", "blue wool"]


def find(db, typed):
    """Return the names that hold the typed text, with % and _ as plain signs."""
    for sign in ["\\", "%", "_"]:
        typed = typed.replace(sign, "\\" + sign)
    return [name for (name,) in db.execute(QUERY, (f"%{typed}%",))]


with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE products (name TEXT)")
    db.executemany("INSERT INTO products VALUES (?)", [(name,) for name in NAMES])
    loose = "SELECT name FROM products WHERE name LIKE ? ORDER BY name"
    print("100% without care:", db.execute(loose, ("%100%%",)).fetchall())
    for typed in ["100%", "WOOL", "o'h", "' OR 1 = 1 --"]:
        print(f"{typed}: {find(db, typed)}")

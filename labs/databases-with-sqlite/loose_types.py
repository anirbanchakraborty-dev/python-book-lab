"""Puts a word in a column of numbers, with and without STRICT."""

import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE loose (pages INTEGER)")
    db.execute("CREATE TABLE firm (pages INTEGER) STRICT")
    for table in ["loose", "firm"]:
        for value in [310, "128", "many"]:
            try:
                db.execute(f"INSERT INTO {table} VALUES (?)", (value,))
            except sqlite3.IntegrityError as error:
                print(f"{table} refuses {value!r}: {error}")
        print(table, db.execute(f"SELECT pages FROM {table}").fetchall())

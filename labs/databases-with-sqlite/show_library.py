"""Prints the three tables of the library."""

from contextlib import closing

from library_db import open_library
from tables import show

with closing(open_library()) as db:
    for table in ["members", "books", "loans"]:
        found = db.execute(f"SELECT * FROM {table}")
        print(table)
        show([column[0] for column in found.description], found.fetchall())
        print()

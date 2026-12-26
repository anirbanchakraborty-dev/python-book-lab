"""Finds a member by name. A placeholder keeps the name out of the query."""

from contextlib import closing

from move_catalog import fresh_library

TYPED = ["Anna Berg", "Nora O'Brien", "x' OR 'a' = 'a", "x'; DELETE FROM loans; --"]
QUERY = "SELECT code, name FROM members WHERE name = ?"

print(QUERY)
with closing(fresh_library()) as db:
    for name in TYPED:
        print(f"    {name!r}: {db.execute(QUERY, (name,)).fetchall()}")

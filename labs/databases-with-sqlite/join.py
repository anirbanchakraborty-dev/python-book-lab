"""Joins two tables, first by hand and then in the database."""

import sqlite3
from contextlib import closing

from move_catalog import fresh_library

with closing(fresh_library()) as db:
    loans = db.execute("SELECT book, member, due FROM loans ORDER BY book").fetchall()
    members = db.execute("SELECT code, name FROM members ORDER BY code").fetchall()

    pairs = 0
    for book, member, due in loans:
        for code, name in members:
            pairs += 1
            fits = member == code
            print(
                f"loan of {book} to {member}, member {code}:", "fits" if fits else "-"
            )
            if fits:
                print(f"    {book}, {name}, {due}")
    print("pairs compared:", pairs)

    print("\nthe database joins three tables")
    db.row_factory = sqlite3.Row
    for row in db.execute(
        """SELECT books.title, members.name, loans.due
           FROM loans
           JOIN books ON books.code = loans.book
           JOIN members ON members.code = loans.member
           ORDER BY loans.due"""
    ):
        print(f"{row['title']}: {row['name']}, due {row['due']}")

    print("\nevery member, with the number of loans")
    for row in db.execute(
        """SELECT members.name, COUNT(loans.book) AS loans
           FROM members
           LEFT JOIN loans ON loans.member = members.code
           GROUP BY members.code
           ORDER BY members.code"""
    ):
        print(f"{row['name']}: {row['loans']}")

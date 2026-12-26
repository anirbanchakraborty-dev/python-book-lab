"""Lends a book in two steps. The second step fails."""

import sqlite3
from contextlib import closing

from move_catalog import fresh_library


def lend(db, book, member, due):
    """Change the book's status and write down the loan."""
    db.execute("UPDATE books SET status = 'lent' WHERE code = ?", (book,))
    print("  step 1, the status:", status(db, book))
    db.execute("INSERT INTO loans VALUES (?, ?, ?)", (book, member, due))
    print("  step 2, the loan is written down")


def status(db, book):
    return db.execute("SELECT status FROM books WHERE code = ?", (book,)).fetchone()[0]


with closing(fresh_library()) as db:
    print("each step saved on its own")
    db.autocommit = True
    try:
        lend(db, "B3", "M9", "2027-04-05")
    except sqlite3.IntegrityError as error:
        print("  step 2 fails:", error)
    print("  B3 is", status(db, "B3"), "and nobody has it")

    db.autocommit = sqlite3.LEGACY_TRANSACTION_CONTROL
    for member in ["M9", "M3"]:
        print("both steps or neither, member", member)
        try:
            with db:
                lend(db, "B5", member, "2027-04-05")
        except sqlite3.IntegrityError as error:
            print("  step 2 fails:", error)
        print("  B5 is", status(db, "B5"))

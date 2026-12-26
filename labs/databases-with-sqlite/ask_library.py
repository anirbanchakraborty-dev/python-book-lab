"""Asks the library six questions."""

from contextlib import closing

from move_catalog import fresh_library

QUESTIONS = [
    "SELECT title FROM books WHERE author = 'Mei Lin'",
    "SELECT title FROM books ORDER BY title",
    "SELECT title FROM books ORDER BY title DESC LIMIT 2",
    "SELECT COUNT(*) FROM books WHERE status = 'lent'",
    "SELECT status, COUNT(*) FROM books GROUP BY status ORDER BY status",
    "SELECT book, due FROM loans WHERE due < '2027-03-30' ORDER BY due",
]

with closing(fresh_library()) as db:
    for question in QUESTIONS:
        print(question)
        for row in db.execute(question):
            print("   ", row)

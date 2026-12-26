"""Lists the books that are late on a day given on the command line."""

import sys
from contextlib import closing
from datetime import date
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from library_db import open_library  # noqa: E402

QUERY = """SELECT books.title, members.name, loans.due
           FROM loans
           JOIN books ON books.code = loans.book
           JOIN members ON members.code = loans.member
           WHERE books.status = 'lent' AND loans.due < ?
           ORDER BY loans.due"""


def main(arguments):
    """Print one line for each late book and return the exit code."""
    try:
        today = date.fromisoformat(arguments[0])
    except (IndexError, ValueError):
        print("Usage: python3 overdue.py DATE, such as 2027-03-30", file=sys.stderr)
        return 1
    with closing(open_library()) as db:
        late = db.execute(QUERY, (today.isoformat(),)).fetchall()
    for title, name, due in late:
        print(f"{title}: {name}, days late: {(today - date.fromisoformat(due)).days}")
    print("late books:", len(late))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

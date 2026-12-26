"""Makes a table from rows with t-strings. Needs Python 3.14 or newer."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from rendering import render  # noqa: E402


def table(head, rows):
    """Return a table in which every cell is escaped."""
    titles = [t"<th>{title}</th>" for title in head]
    lines = []
    for row in rows:
        cells = [t"<td>{cell}</td>" for cell in row]
        lines.append(t"<tr>{cells}</tr>\n")
    return render(t"<table>\n<tr>{titles}</tr>\n{lines}</table>")


print(table(["title", "pages"], [("Bread & Salt", 128), ("<Untitled>", 0)]))

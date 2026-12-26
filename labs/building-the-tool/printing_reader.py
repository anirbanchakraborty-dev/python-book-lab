"""Reads a log and prints the bad lines, which only a person can use."""

import csv
from pathlib import Path

from tempcheck.reading import Reading, read_log, read_row


def read_and_print(path: Path) -> list[Reading]:
    """Return the good readings and print a line for each bad one."""
    readings = []
    with open(path, encoding="utf-8", newline="") as file:
        rows = csv.reader(file)
        next(rows)
        for row in rows:
            try:
                readings.append(read_row(row))
            except ValueError as error:
                print(f"line {rows.line_num}: {error}")
    return readings


if __name__ == "__main__":
    path = Path("examples/bad_line.csv")
    print("The reader that prints:")
    readings = read_and_print(path)
    print("  given back:", len(readings), "readings, and no word about a bad line")

    print("The reader that returns:")
    log = read_log(path)
    print("  given back:", len(log.readings), "readings and", log.bad_lines)

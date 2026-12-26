"""Reads whole logs, first from a list of lines and then from files."""

from pathlib import Path

from tempcheck.reading import LogError, read_lines, read_log

lines = [
    "time,celsius",
    "2027-03-01 00:00,18.4",
    "2027-03-01 01:00,warm",
    "2027-03-01 02:00,17.6",
]
for item in read_lines(lines):
    print(item)

for name in ["bad_line.csv", "empty.csv", "only_first_line.csv", "missing.csv"]:
    print()
    print(name)
    try:
        log = read_log(Path("examples") / name)
        print("  good:", len(log.readings), " bad:", len(log.bad_lines))
    except LogError as error:
        print("  LogError:", error)

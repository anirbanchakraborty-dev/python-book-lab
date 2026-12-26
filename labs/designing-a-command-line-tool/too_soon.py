"""Checks a log, but was written before anyone asked about an empty file."""

import csv
import sys

outside = 0
with open(sys.argv[1], encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        if not 10 <= float(row["celsius"]) <= 30:
            outside = outside + 1

print("Readings outside the range:", outside)
if outside:
    sys.exit(1)
print("The log is fine.")

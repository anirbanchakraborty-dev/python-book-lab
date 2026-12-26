"""Checks a log, and treats a log without readings as an error."""

import csv
import sys

outside = 0
readings = 0
with open(sys.argv[1], encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        readings = readings + 1
        if not 10 <= float(row["celsius"]) <= 30:
            outside = outside + 1

if readings == 0:
    print("The log holds no readings, so nothing was checked.", file=sys.stderr)
    sys.exit(2)
print("Readings outside the range:", outside, "of", readings)
if outside:
    sys.exit(1)
print("The log is fine.")

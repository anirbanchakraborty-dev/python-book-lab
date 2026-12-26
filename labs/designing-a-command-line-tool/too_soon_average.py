"""Works out an average, and was also written before anyone asked."""

import csv
import sys

with open(sys.argv[1], encoding="utf-8", newline="") as file:
    values = [float(row["celsius"]) for row in csv.DictReader(file)]

print(f"Average: {sum(values) / len(values):.1f}")

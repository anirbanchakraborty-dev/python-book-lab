"""Makes a year of invented temperatures, the same year each time it runs."""

import csv
import random
from datetime import date, timedelta
from pathlib import Path

# The mean of each month in an invented town, from January to December.
MEANS = [4, 6, 10, 14, 19, 23, 26, 25, 20, 15, 9, 5]

chance = random.Random(2025)
day, change = date(2025, 1, 1), 0
rows = []
while day.year == 2025:
    # Half of yesterday's difference stays, so warm days come together.
    change = change / 2 + chance.randrange(-40, 41) / 10
    rows.append([day.isoformat(), round(MEANS[day.month - 1] + change, 1)])
    day += timedelta(days=1)

path = Path("year.csv")
before = path.read_text(encoding="utf-8") if path.exists() else ""
with path.open("w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file, lineterminator="\n")
    writer.writerow(["date", "temperature"])
    writer.writerows(rows)
print("days written:", len(rows))
print("first and last:", rows[0], rows[-1])
print("the same as the file that was here:", before == path.read_text(encoding="utf-8"))

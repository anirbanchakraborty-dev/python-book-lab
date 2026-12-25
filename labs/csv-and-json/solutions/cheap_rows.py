import csv
from decimal import Decimal

LIMIT = Decimal("5")

with open("purchases.csv", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    columns = reader.fieldnames
    cheap = [row for row in reader if Decimal(row["price"]) < LIMIT]

with open("cheap.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(cheap)

with open("cheap.csv", encoding="utf-8") as file:
    print(file.read(), end="")

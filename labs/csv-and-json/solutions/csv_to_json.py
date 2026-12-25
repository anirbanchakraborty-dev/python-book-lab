import csv
import json

with open("purchases.csv", encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))

for row in rows:
    row["quantity"] = int(row["quantity"])

with open("purchases.json", "w", encoding="utf-8") as file:
    json.dump(rows, file, indent=2)

with open("purchases.json", encoding="utf-8") as file:
    lines = file.read().splitlines()
print("\n".join(lines[:7]))
print(len(json.loads("\n".join(lines))), "rows")

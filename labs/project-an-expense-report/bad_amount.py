import csv

total = 0
with open("expenses.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        total += float(row["amount"])

print("Total:", total)

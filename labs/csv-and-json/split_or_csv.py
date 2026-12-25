import csv

with open("purchases.csv", encoding="utf-8", newline="") as file:
    lines = file.read().splitlines()

print(lines[2].split(","))
print(list(csv.reader(lines))[2])

sales = [
    ("north", 120),
    ("south", 80),
    ("north", 45),
    ("west", 200),
    ("south", 30),
]

totals = {}
for region, amount in sales:
    totals[region] = totals.get(region, 0) + amount

for region, total in totals.items():
    print(f"{region:<6}{total:>5}")

assert sum(totals.values()) == 475

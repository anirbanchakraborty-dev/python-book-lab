takings = [
    [120, 90, 60],
    [100, 80, 95],
]

by_shop = [sum(row) for row in takings]
by_day = [sum(day) for day in zip(takings[0], takings[1])]
print("Each shop:", by_shop)
print("Each day:", by_day)
assert sum(by_shop) == sum(by_day)

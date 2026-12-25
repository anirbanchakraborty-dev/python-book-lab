products = [(f"P{number}", number * 2) for number in range(1, 1001)]
orders = [f"P{number}" for number in range(5, 1001, 5)]

steps = 0
prices = {}
for code, price in products:
    steps += 1
    prices[code] = price

total = 0
for order in orders:
    steps += 1
    total += prices[order]

print(len(orders), "orders cost", total)
print("Steps:", steps)

RATE = 1.25  # how much of the other currency one dollar buys

dollars = [12, 8, 30, 5]
converted = []
for price in dollars:
    converted.append(price * RATE)

print(converted)

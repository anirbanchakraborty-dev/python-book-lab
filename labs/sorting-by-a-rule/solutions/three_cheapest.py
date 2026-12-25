things = [("lamp", 40), ("mug", 8), ("tray", 15), ("spoon", 3)]

by_price = sorted(things, key=lambda thing: thing[1])
for name, price in by_price[:3]:
    print(name, price)

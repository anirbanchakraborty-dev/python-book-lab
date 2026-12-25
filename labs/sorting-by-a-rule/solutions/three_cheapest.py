prices = {"kettle": 40, "mug": 8, "tray": 15, "teapot": 28, "spoon": 3}

by_price = sorted(prices.items(), key=lambda item: item[1])
for name, price in by_price[:3]:
    print(name, price)

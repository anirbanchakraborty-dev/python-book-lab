prices = {"kettle": 40, "mug": 8, "tray": 15, "teapot": 28}

half_price = {name: price / 2 for name, price in prices.items() if price > 20}
print(half_price)

from tabulate import tabulate

prices = [["apples", 2.4, 12], ["pears", 3.15, 7], ["plums", 10, 140]]
print(tabulate(prices, headers=["fruit", "price", "left"], floatfmt=".2f"))

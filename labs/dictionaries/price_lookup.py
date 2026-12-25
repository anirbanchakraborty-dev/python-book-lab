prices = {"soap": 3, "towel": 12, "brush": 5}

product = input("Product: ")
if product in prices:
    print(f"{product} costs {prices[product]} dollars.")
else:
    print(f"There is no price for {product}.")

prices = {"tea": 2.5, "cake": 3.75}

with open("prices.txt", "w", encoding="utf-8") as file:
    for name, price in prices.items():
        print(name, price, sep=": ", file=file)

print("The file holds:")
with open("prices.txt", encoding="utf-8") as file:
    print(file.read(), end="")

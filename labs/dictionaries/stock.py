stock = {"soap": 40, "towel": 15}
print(stock)

stock["brush"] = 22
print("add:   ", stock)

stock["soap"] = 38
print("change:", stock)

stock["towel"] -= 1
print("sell:  ", stock)

del stock["brush"]
print("del:   ", stock)

print(len(stock), "soap" in stock, "brush" in stock)

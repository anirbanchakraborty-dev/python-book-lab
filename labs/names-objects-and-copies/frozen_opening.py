opening = frozendict({"Mon": 9, "Sat": 10})
print(opening["Sat"])
print(opening.get("Sun", "closed"))

summer = opening | {"Sat": 8}
print(opening)
print(summer)

prices = {opening: "winter", summer: "summer"}
print(prices[summer])

buses = [("10", "Harbor"), ("9", "Museum"), ("101", "Airport"), ("25", "Park")]

print(sorted(buses, key=lambda bus: int(bus[0])))

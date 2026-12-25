def label(name, price, unit="kg"):
    """Return the text of a price label."""
    return f"{name}: {price:.2f} per {unit}"


print(label("Apples", 2.4))
print(label("Eggs", 3.6, "dozen"))
print(label("Milk", 1.1, unit="liter"))

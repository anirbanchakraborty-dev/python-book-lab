def add_order(total, price):
    """Return a total with the price of an order added."""
    return total + price


total = 100
total = add_order(total, 42)
print(total)
print(add_order(0, 42))

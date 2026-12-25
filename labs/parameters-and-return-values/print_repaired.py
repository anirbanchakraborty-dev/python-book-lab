def add_delivery(price):
    """Return a price with 5 for delivery added."""
    return price + 5


first = add_delivery(20)
print("first is", first)
second = add_delivery(30)
print("Both orders:", first + second)

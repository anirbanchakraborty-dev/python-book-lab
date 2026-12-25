def add_delivery(price):
    """Print a price with 5 for delivery added."""
    print(price + 5)


first = add_delivery(20)
print("first is", first)
second = add_delivery(30)
print("Both orders:", first + second)

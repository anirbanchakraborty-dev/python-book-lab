total = 100


def add_order(price):
    """Add the price of an order to the total outside."""
    global total
    total = total + price


add_order(42)
print(total)
add_order(42)
print(total)

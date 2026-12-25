def raise_price(price):
    """Return a price with 3 added."""
    price += 3
    print("inside:", price)
    return price


price = 20
new_price = raise_price(price)
print("outside:", price)
print("returned:", new_price)

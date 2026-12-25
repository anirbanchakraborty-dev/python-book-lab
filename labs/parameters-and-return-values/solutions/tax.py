def price_with_tax(price, percent=8):
    """Return a price with sales tax added."""
    return price + price * percent / 100


print(f"{price_with_tax(50):.2f}")
print(f"{price_with_tax(50, 20):.2f}")
print(f"{price_with_tax(50, percent=0):.2f}")
print(f"{price_with_tax(12.5) + price_with_tax(7.5):.2f}")

def check_price(text):
    """Return a price given as text, and refuse one that is below zero."""
    price = float(text)
    if price < 0:
        raise ValueError("a price cannot be below zero")
    return price


while True:
    try:
        price = check_price(input("Price: "))
        break
    except ValueError as error:
        print("Try again:", error)

print(f"The new price is {price:.2f}.")

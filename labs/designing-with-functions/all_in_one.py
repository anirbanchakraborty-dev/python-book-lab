def bill():
    """Ask about a bill, work out each share and print it."""
    price = int(input("Price: "))
    tip = int(input("Tip in percent: "))
    people = int(input("People: "))
    total = price + price * tip / 100
    print(f"Each pays {total / people:.2f}")


bill()

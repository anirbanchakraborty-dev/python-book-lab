bill = float(input("Bill: "))
percent = float(input("Tip in percent: "))

tip = bill * percent / 100
print(f"Tip:   {tip:>8.2f}")
print(f"Total: {bill + tip:>8.2f}")

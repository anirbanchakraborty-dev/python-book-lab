from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")
TAX = Decimal("0.085")

items = [("soup", "4.95", 2), ("bread", "1.35", 3), ("tea", "2.20", 2)]

total = Decimal("0")
for name, price, count in items:
    line = Decimal(price) * count
    total += line
    print(f"{name:<8}{count} x {price:>5}{line:>8}")

tax = (total * TAX).quantize(CENT, rounding=ROUND_HALF_UP)
print(f"{'tax':<17}{tax:>8}")
print(f"{'to pay':<17}{total + tax:>8}")

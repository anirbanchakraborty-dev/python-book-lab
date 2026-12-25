from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")

tax = Decimal("12.50") * Decimal("0.077")
print(tax)
print(tax.quantize(CENT))

half = Decimal("0.125")
print(half.quantize(CENT))
print(half.quantize(CENT, rounding=ROUND_HALF_UP))

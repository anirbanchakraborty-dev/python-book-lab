from fractions import Fraction

cans = [Fraction(2, 3), Fraction(1, 2), Fraction(3, 4)]
total = sum(cans)
print("In all:", total, "cans")
print("Full cans:", total // 1, "and", total % 1, "of another")
print("For each of 4 rooms:", total / 4)

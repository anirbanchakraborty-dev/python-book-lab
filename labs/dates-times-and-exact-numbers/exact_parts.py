from fractions import Fraction

third = Fraction(1, 3)
print(third)
print(third + third + third == 1)
print(Fraction(3, 4) + Fraction(1, 6))
print(Fraction(6, 8))
print(Fraction("0.1"), Fraction(1, 10) * 3)
print(float(Fraction(3, 8)))
print(Fraction(7, 2).numerator, Fraction(7, 2).denominator)

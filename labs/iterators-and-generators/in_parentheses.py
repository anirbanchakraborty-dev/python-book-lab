"""Writes a generator as an expression in parentheses."""

prices = [4, 9, 25, 3, 30]

in_a_list = [price * 2 for price in prices]
one_by_one = (price * 2 for price in prices)
print(in_a_list)
print(type(one_by_one).__name__)
print(next(one_by_one), next(one_by_one))
print("the rest:", list(one_by_one))

print("sum:", sum(price * 2 for price in prices))


def above_twenty(price):
    print("  look at", price)
    return price > 20


print("any() stops as soon as it knows")
print(any(above_twenty(price) for price in prices))

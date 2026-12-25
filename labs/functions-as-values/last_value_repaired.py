"""Three repairs, each of which keeps the value of its own turn."""

from functools import partial


def times(factor):
    """Each call has its own factor, which the function remembers."""
    return lambda number: number * factor


def product(factor, number):
    return factor * number


print("a function that makes it:", [times(factor)(10) for factor in [2, 3, 4]])

multiply = []
for factor in [2, 3, 4]:
    multiply.append(partial(product, factor))
print("partial:", [function(10) for function in multiply])

multiply = []
for factor in [2, 3, 4]:
    multiply.append(lambda number, factor=factor: number * factor)
print("a default value:", [function(10) for function in multiply])

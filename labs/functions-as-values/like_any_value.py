"""Stores a function, puts functions in a dictionary and passes one on."""


def double(number):
    return number * 2


def half(number):
    return number / 2


change = double
print("another name for it:", change(10), change is double)
print("its own name is still:", change.__name__)

changes = {"twice": double, "half": half}
print("from a dictionary:", changes["half"](10))


def apply_twice(function, value):
    return function(function(value))


print("passed to a function:", apply_twice(double, 10))
print("without the call:", type(double).__name__)
print("with the call:", type(double(10)).__name__)

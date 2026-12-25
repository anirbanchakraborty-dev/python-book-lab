"""The same wrapper, which now returns what the function returned."""

from functools import wraps


def announced(function):
    @wraps(function)
    def wrapper(*args):
        print("working out", function.__name__)
        return function(*args)

    return wrapper


@announced
def total(prices):
    return sum(prices)


bill = total([4, 9, 25])
print("the bill:", bill)
print("with a tip:", bill + 5)

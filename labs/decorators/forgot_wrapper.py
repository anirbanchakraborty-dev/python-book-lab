"""A decorator that forgets to return its wrapper."""

from functools import wraps


def announced(function):
    @wraps(function)
    def wrapper(*args):
        print("working out", function.__name__)
        return function(*args)


@announced
def total(prices):
    return sum(prices)


print("the name total leads to", total)
print("the bill:", total([4, 9, 25]))

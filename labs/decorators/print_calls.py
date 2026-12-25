"""Wraps a function so that each call and each answer is printed."""

from functools import wraps


def shown(function):
    """Print each call of a function, and what it returns."""

    @wraps(function)
    def wrapper(*args, **kwargs):
        values = [repr(value) for value in args]
        named = [f"{name}={value!r}" for name, value in kwargs.items()]
        call = f"{function.__name__}({', '.join(values + named)})"
        print("call  ", call)
        result = function(*args, **kwargs)
        print("return", call, "->", repr(result))
        return result

    return wrapper


@shown
def ticket_price(age, evening=False):
    price = 6 if age < 18 else 12
    return price + 3 if evening else price


@shown
def factorial(n):
    return 1 if n == 0 else n * factorial(n - 1)


print(ticket_price(15) + ticket_price(40, evening=True))
print()
print(factorial(3))

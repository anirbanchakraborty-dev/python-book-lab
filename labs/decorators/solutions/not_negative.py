"""A decorator that refuses negative numbers before the function runs."""

from functools import wraps


def not_negative(function):
    @wraps(function)
    def wrapper(*args):
        for value in args:
            if value < 0:
                raise ValueError(f"{function.__name__} was given {value}")
        return function(*args)

    return wrapper


@not_negative
def area(width, height):
    return width * height


print(area(3, 4))
print(area(0, 4))
try:
    print(area(3, -4))
except ValueError as error:
    print("ValueError:", error)

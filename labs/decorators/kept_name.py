"""Compares a wrapper without functools.wraps and one with it."""

from functools import wraps


def plain(function):
    def wrapper(*args):
        return function(*args)

    return wrapper


def careful(function):
    @wraps(function)
    def wrapper(*args):
        return function(*args)

    return wrapper


@plain
def area(width, height):
    """Return the area of a rectangle."""
    return width * height


@careful
def edge(width, height):
    """Return the way around a rectangle."""
    return 2 * (width + height)


print("without wraps:", area.__name__, area.__doc__)
print("with wraps:   ", edge.__name__, "-", edge.__doc__)
print("the function inside:", edge.__wrapped__(3, 4), edge.__wrapped__ is not edge)

"""Puts two decorators on one function, in both orders."""

from functools import wraps


def bold(function):
    @wraps(function)
    def wrapper():
        return "*" + function() + "*"

    return wrapper


def in_brackets(function):
    @wraps(function)
    def wrapper():
        return "[" + function() + "]"

    return wrapper


@bold
@in_brackets
def open_sign():
    return "open"


@in_brackets
@bold
def closed_sign():
    return "closed"


print(open_sign())
print(closed_sign())

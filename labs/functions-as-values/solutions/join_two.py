"""Joins two functions into one, and then any number of them."""


def joined(first, second):
    """Return a function that gives its value to first, then to second."""

    def both(value):
        return second(first(value))

    return both


def joined_all(*functions):
    """Join any number of functions, in order."""

    def every_one(value):
        for function in functions:
            value = function(value)
        return value

    return every_one


count_words = joined(str.split, len)
print(count_words("one ticket to Oslo"))

tidy = joined_all(str.strip, str.lower, str.title)
print(tidy("  nEW yORK "))
print("the order matters:", joined(abs, str)(-5), joined(str, len)(-5))
print("no functions at all:", joined_all()("tea"))

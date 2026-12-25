def is_even(number):
    """Return whether a whole number, 0 or more, is even."""
    if number < 2:
        return number == 0
    return is_even(number - 2)


print(is_even(6))
print(is_even(7))

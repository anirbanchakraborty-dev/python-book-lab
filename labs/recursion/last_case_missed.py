def is_even(number):
    """Return whether a whole number is even, or try to."""
    if number == 0:
        return True
    return is_even(number - 2)


print(is_even(6))
print(is_even(7))

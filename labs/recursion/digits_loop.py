def digit_sum(number):
    """Return the sum of the digits of a whole number, 0 or more."""
    total = 0
    while number > 0:
        total += number % 10
        number //= 10
    return total


print(digit_sum(7))
print(digit_sum(4073))

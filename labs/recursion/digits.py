def digit_sum(number):
    """Return the sum of the digits of a whole number, 0 or more."""
    if number < 10:
        return number
    return number % 10 + digit_sum(number // 10)


print(digit_sum(7))
print(digit_sum(4073))

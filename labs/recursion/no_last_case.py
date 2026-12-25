def digit_sum(number):
    """Return the sum of the digits, or try to."""
    return number % 10 + digit_sum(number // 10)


print(digit_sum(4073))

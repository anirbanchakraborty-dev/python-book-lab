def factorial(number):
    """Return 1 * 2 * 3 and so on up to a whole number, 0 or more."""
    if number == 0:
        return 1
    return number * factorial(number - 1)


def factorial_loop(number):
    """Return the same product, found by a loop."""
    product = 1
    for factor in range(2, number + 1):
        product *= factor
    return product


print(factorial(0), factorial_loop(0))
print(factorial(5), factorial_loop(5))
print(factorial(20), factorial_loop(20))

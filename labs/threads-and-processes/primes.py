"""Work that computes and never waits."""

PARTS = [(0, 250_000), (250_000, 500_000), (500_000, 750_000), (750_000, 1_000_000)]


def count_primes(limits):
    """Count the primes from the first limit up to, not including, the second."""
    first, last = limits
    count = 0
    for number in range(max(first, 2), last):
        divisor = 2
        while divisor * divisor <= number and number % divisor != 0:
            divisor += 1
        if divisor * divisor > number:
            count += 1  # no divisor was found
    return count

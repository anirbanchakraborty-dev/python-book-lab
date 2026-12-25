"""Fills a table of Fibonacci numbers from the smallest case up."""

answers = {}


def kept(n):
    """Work from the top down, and keep each answer."""
    if n not in answers:
        answers[n] = n if n < 2 else kept(n - 1) + kept(n - 2)
    return answers[n]


def table(n):
    """Return the numbers from fibonacci(0) to fibonacci(n)."""
    numbers = [0, 1]
    while len(numbers) <= n:
        numbers.append(numbers[-1] + numbers[-2])
    return numbers[: n + 1]


def last_two(n):
    """Return fibonacci(n) and keep only two numbers at a time."""
    before, after = 0, 1
    for _ in range(n):
        before, after = after, before + after
    return before


for n in range(2, 9):
    print(f"n = {n}: {table(n)}")
print("90:", table(90)[90], last_two(90), kept(90))

answers.clear()
try:
    kept(5000)
except RecursionError as error:
    print("5,000 from the top down:", type(error).__name__)
print("5,000 from below:", len(str(last_two(5000))), "digits")

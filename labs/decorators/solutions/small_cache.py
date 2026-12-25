"""A small version of functools.cache."""

from functools import wraps


def remembered(function):
    """Keep each answer in a dictionary, with the arguments as its key."""
    answers = {}

    @wraps(function)
    def wrapper(*args):
        if args not in answers:
            answers[args] = function(*args)
        return answers[args]

    wrapper.answers = answers
    return wrapper


worked_out = 0


@remembered
def fibonacci(n):
    global worked_out
    worked_out += 1
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(30), "after working out", worked_out, "answers")
print(fibonacci(30), "after working out", worked_out, "answers")
print("kept for 5:", fibonacci.answers[(5,)])


@remembered
def total(prices):
    return sum(prices)


print(total((4, 9)))
try:
    total([4, 9])
except TypeError:
    print("TypeError: a list cannot be a key")

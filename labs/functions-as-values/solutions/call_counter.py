"""Gives back a function that counts how often it is called."""


def counted(function):
    calls = 0

    def with_count(*args, **kwargs):
        nonlocal calls
        calls += 1
        print(f"call {calls} of {function.__name__}")
        return function(*args, **kwargs)

    return with_count


counted_round = counted(round)
print(counted_round(3.7))
print(counted_round(3.14159, 2))
counted_sorted = counted(sorted)
print(counted_sorted("cab", reverse=True))
print(counted_round(9.99, ndigits=1))

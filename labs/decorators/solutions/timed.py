"""A decorator that says how long each call took."""

import time
from functools import wraps


def timed(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            seconds = time.perf_counter() - start
            print(f"{function.__name__} took {seconds:.2f} seconds")

    return wrapper


@timed
def make_tea(cups):
    time.sleep(0.2)
    return f"{cups} cups of tea"


print(make_tea(2))

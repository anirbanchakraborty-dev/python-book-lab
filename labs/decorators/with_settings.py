"""A decorator with a setting is a function that makes a decorator."""

from functools import wraps


def repeat(times):
    print(f"repeat({times}) makes a decorator")

    def decorator(function):
        print(f"the decorator is given {function.__name__}")

        @wraps(function)
        def wrapper(*args, **kwargs):
            print("the wrapper is called")
            for _ in range(times):
                result = function(*args, **kwargs)
            return result

        return wrapper

    return decorator


@repeat(times=3)
def ring(bell):
    print(f"   {bell} bell")


print("The program starts")
ring("front")

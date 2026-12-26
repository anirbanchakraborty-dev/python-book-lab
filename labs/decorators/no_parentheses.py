"""The setting has a default value, and the parentheses are missing."""

from functools import wraps


def repeat(times=2):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = function(*args, **kwargs)
            return result

        return wrapper

    return decorator


@repeat
def ring(bell):
    print(f"   {bell} bell")


print("The program starts")
ring("front")
print("the name ring leads to", ring.__name__)

"""Writes a decorator, uses it by hand and then with the @ line."""


def loudly(function):
    """Take a function and give back another in its place."""
    print(f"loudly() is given {function.__name__}")

    def wrapper(name):
        return function(name).upper() + "!"

    return wrapper


def greet(name):
    return f"hello {name}"


print(greet("Anna"))
greet = loudly(greet)
print(greet("Anna"))


@loudly
def goodbye(name):
    return f"goodbye {name}"


print("goodbye has not been called yet")
print(goodbye("Omar"))

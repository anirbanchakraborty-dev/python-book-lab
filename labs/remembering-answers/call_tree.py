"""Prints the tree of calls for the fifth Fibonacci number."""


def fibonacci(n, level=0):
    print("    " * level + f"fibonacci({n})")
    if n < 2:
        return n
    return fibonacci(n - 1, level + 1) + fibonacci(n - 2, level + 1)


print("answer:", fibonacci(5))

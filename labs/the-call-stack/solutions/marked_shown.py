def double(number):
    """Return twice a number."""
    result = number * 2
    print("    double: number", number, "result", result)
    return result


def add_doubles(first, second):
    """Return the sum of the doubles of two numbers."""
    print("add_doubles: first", first, "second", second)
    left = double(first)
    print("add_doubles: left", left)
    right = double(second)
    print("add_doubles: right", right)
    return left + right


answer = add_doubles(3, 5)
print(answer)

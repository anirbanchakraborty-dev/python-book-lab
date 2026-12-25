"""Adds the numbers from 1 to 4 by recursion, then with a stack of its own."""


def total(number):
    """Python keeps every unfinished call on the call stack."""
    if number == 0:
        return 0
    return number + total(number - 1)


def total_with_stack(number):
    """The unfinished additions are kept in a list."""
    waiting = []
    while number > 0:
        waiting.append(number)
        print("push", number, waiting)
        number = number - 1
    result = 0
    while waiting:
        result = result + waiting.pop()
        print("pop, result", result, waiting)
    return result


print(total(4))
print(total_with_stack(4))

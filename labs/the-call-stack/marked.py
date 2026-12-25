def double(number):
    """Return twice a number."""
    result = number * 2
    # Draw the stack here, the second time this line is reached.
    return result


def add_doubles(first, second):
    """Return the sum of the doubles of two numbers."""
    left = double(first)
    right = double(second)
    return left + right


answer = add_doubles(3, 5)
print(answer)

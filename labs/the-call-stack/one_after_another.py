def half(number):
    """Return half of a number, saying when it starts and ends."""
    print("    enter half: number", number)
    print("    leave half: returns", number // 2)
    return number // 2


def two_halves(first, second):
    """Return the sum of the halves of two numbers."""
    print("enter two_halves")
    left = half(first)
    right = half(second)
    print("leave two_halves: left", left, "right", right)
    return left + right


print(two_halves(6, 10))

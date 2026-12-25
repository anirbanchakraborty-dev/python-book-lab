def largest(first, second, third):
    """Return the largest of three numbers."""
    if first >= second and first >= third:
        return first
    if second >= third:
        return second
    return third


print(largest(9, 4, 7))
print(largest(4, 9, 7))
print(largest(4, 7, 9))
print(largest(5, 5, 5))
print(largest(-3, -8, -5))

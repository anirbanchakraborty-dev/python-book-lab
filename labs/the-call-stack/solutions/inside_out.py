def double(number):
    """Return twice a number, saying when it starts and ends."""
    print("enter double: number", number)
    print("leave double: returns", number * 2)
    return number * 2


print(double(double(double(3))))

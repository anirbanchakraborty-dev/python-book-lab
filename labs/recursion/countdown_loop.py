def count_down(number):
    """Print a number and every smaller one down to 1."""
    while number > 0:
        print(number)
        number -= 1
    print("go")


count_down(3)

def count_down(number):
    """Print a number and every smaller one down to 1."""
    if number == 0:
        print("go")
    else:
        print(number)
        count_down(number - 1)


count_down(3)

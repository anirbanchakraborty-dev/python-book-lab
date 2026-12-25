def print_triangle():
    """Print a triangle of stars, four rows high."""
    for width in range(1, 5):
        print("*" * width)


for count in range(3):
    print_triangle()

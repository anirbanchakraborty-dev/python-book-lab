def tidy(toys, box):
    """Move the last toy into the box."""
    box.append(toys.pop())
    toys = []


floor = ["car", "ball", "kite"]
shelf = ["robot"]
tidy(floor, shelf)
print(floor)
print(shelf)

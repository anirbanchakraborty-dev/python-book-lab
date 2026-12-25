"""Collects any arguments, and passes them on."""


def show(*args, **kwargs):
    print("args:", args, " kwargs:", kwargs)


show()
show("tea", 2)
show("tea", 2, milk=True, sugar=0)

order = ("coffee", 1)
extras = {"milk": False}
print("The stars also open a tuple and a dictionary")
show(order, extras)
show(*order, **extras)


def announced(function, *args, **kwargs):
    """Call a function with whatever arguments came after it."""
    print("calling", function.__name__)
    return function(*args, **kwargs)


print(announced(round, 2.71828, 2))
print(announced(sorted, [3, 1, 2], reverse=True))

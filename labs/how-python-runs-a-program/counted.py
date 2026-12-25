"""Counts the references to one object, and shows when it is freed."""

from sys import getrefcount


class Cup:
    def __del__(self):
        print("    the cup is freed")


def show(step, thing_count):
    # getrefcount counts its own argument too, so one is taken off.
    print(f"{step:28} {thing_count - 1}")


cup = Cup()
show("cup = Cup()", getrefcount(cup))
mug = cup
show("mug = cup", getrefcount(cup))
shelf = [cup, cup]
show("shelf = [cup, cup]", getrefcount(cup))
shelf.pop()
show("shelf.pop()", getrefcount(cup))
del mug
show("del mug", getrefcount(cup))
shelf.clear()
show("shelf.clear()", getrefcount(cup))
print("cup = None")
cup = None
print("the next line runs")

"""Stores the list itself, which is then emptied by the undoing."""


def colors(chosen, found, copy):
    """Collect every way to paint two doors red or blue."""
    if len(chosen) == 2:
        found.append(chosen.copy() if copy else chosen)
        return
    for color in ["red", "blue"]:
        chosen.append(color)
        colors(chosen, found, copy)
        chosen.pop()


for copy in [False, True]:
    found = []
    colors([], found, copy)
    print("copied:" if copy else "not copied:", found)

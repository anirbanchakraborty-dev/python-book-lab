"""Turns a list round in two ways and counts the extra places each one uses."""


def into_a_new_list(items):
    """Copy the items from the last to the first. The old list is unchanged."""
    turned = []
    for place in range(len(items) - 1, -1, -1):
        turned.append(items[place])
    return turned, len(turned)


def in_place(items):
    """Swap the two ends, then the next two, using one place to hold an item."""
    left = 0
    right = len(items) - 1
    while left < right:
        held = items[left]
        items[left] = items[right]
        items[right] = held
        print("  swapped", left, "and", right, items)
        left = left + 1
        right = right - 1
    return items, 1


songs = ["Rain", "Lamp", "Home", "Coast", "Kite"]
turned, extra = into_a_new_list(songs)
print("New list:", turned, "extra places:", extra)
print("Before:  ", songs)
turned, extra = in_place(songs)
print("In place:", turned, "extra places:", extra)

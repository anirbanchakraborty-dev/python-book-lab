def pack(thing, bag=None):
    """Put a thing in a bag, or in a new bag, and return the bag."""
    if bag is None:
        bag = []
    bag.append(thing)
    return bag


print(pack("map"))
print(pack("torch"))
print(pack("rope", ["tent"]))
print(pack("whistle"))

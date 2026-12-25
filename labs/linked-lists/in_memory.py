"""Follows a linked list through memory, where the items lie in any order."""

# Each address holds a title and the address of the next song. 0 is the end.
memory = {
    120: ("Home", 0),
    340: ("Rain", 580),
    580: ("Lamp", 120),
}


def follow(first):
    """Print each item and the address where the next one is found."""
    address = first
    while address != 0:
        title, following = memory[address]
        print(f"at {address}: {title}, next at {following}")
        address = following


follow(340)
print()
memory[260] = ("Coast", 580)
memory[340] = ("Rain", 260)
print("Coast is written at 260, and one address in Rain is changed")
follow(340)

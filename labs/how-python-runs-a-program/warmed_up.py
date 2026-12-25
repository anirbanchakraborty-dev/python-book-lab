"""Shows how the interpreter changes instructions that run often."""

import dis


def cost(price, count):
    return price * count


def instructions():
    """Return the names of the instructions as they are now."""
    steps = dis.get_instructions(cost, adaptive=True)
    return ", ".join(step.opname for step in steps)


print("before the first call")
print(" ", instructions())
for number in range(1000):
    cost(number, 3)
print("after 1,000 calls with whole numbers")
print(" ", instructions())
print("still right with other values:", cost("ab", 3))

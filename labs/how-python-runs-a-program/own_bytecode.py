"""Prints the bytecode of one of its own functions."""

import dis


def cost(price, count):
    total = price * count
    return total + 2


print("cost(5, 3) is", cost(5, 3))
dis.dis(cost)

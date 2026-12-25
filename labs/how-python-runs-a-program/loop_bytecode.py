"""Prints the bytecode of a loop, with its two jumps."""

import dis


def countdown(number):
    while number > 0:
        number = number - 1
    return number


dis.dis(countdown)

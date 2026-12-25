"""Traces the bytecode of two functions, as you would on paper."""

from stack_machine import run


def cost(price, count):
    total = price * count
    return total + 2


def countdown(number):
    while number > 0:
        number = number - 1
    return number


print("cost(5, 3)")
answer = run(cost, 5, 3)
print("returns", answer, "as Python does:", answer == cost(5, 3))

print("\ncountdown(2)")
answer = run(countdown, 2)
print("returns", answer, "as Python does:", answer == countdown(2))

"""Checks a paper trace of a function with a decision."""

from stack_machine import run


def larger(first, second):
    if first > second:
        return first
    return second


for pair in [(7, 4), (4, 7)]:
    print(f"larger{pair}")
    answer = run(larger, *pair)
    print("returns", answer, "as Python does:", answer == larger(*pair))

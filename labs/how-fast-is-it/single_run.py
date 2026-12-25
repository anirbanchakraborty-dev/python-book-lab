"""Times one short run of two versions, five times over."""

import time

from shopping_text import join, plus


def once(function):
    """Return the nanoseconds of a single call."""
    start = time.perf_counter_ns()
    function()
    return time.perf_counter_ns() - start


for attempt in range(1, 6):
    first = once(plus)
    second = once(join)
    if first == second:
        verdict = "neither"
    else:
        verdict = "plus" if first < second else "join"
    print(f"try {attempt}: plus {first} ns, join {second} ns, quicker: {verdict}")

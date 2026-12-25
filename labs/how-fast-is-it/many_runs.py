"""Times the same two versions 100,000 times each, and repeats that."""

import timeit

from shopping_text import join, plus

LOOPS = 100_000

for function in [plus, join]:
    times = timeit.repeat(function, number=LOOPS, repeat=5)
    each = sorted(seconds / LOOPS * 1e9 for seconds in times)
    shown = ", ".join(f"{nanoseconds:.1f}" for nanoseconds in each)
    print(f"{function.__name__}: {shown} ns, smallest {each[0]:.1f}")

"""A small timeit.repeat, tested with a clock that is not real."""

import time


def own_repeat(function, number, repeat, clock=time.perf_counter):
    """Return the time of each round, and a round calls the function often."""
    times = []
    for _ in range(repeat):
        start = clock()
        for _ in range(number):
            function()
        times.append(clock() - start)
    return times


calls = 0


def work():
    global calls
    calls += 1


readings = iter([10, 13, 20, 22, 30, 35])
times = own_repeat(work, number=4, repeat=3, clock=lambda: next(readings))
print("rounds:", times, "best:", min(times))
print("calls:", calls)

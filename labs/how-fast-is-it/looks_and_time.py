"""Sets the counted looks beside the measured time."""

import timeit

from repeats import looks_with_list, with_list

print("  items        looks   time, ms   ns for each look")
for count in [1000, 2000, 4000, 8000]:
    values = list(range(count))
    looks = looks_with_list(count)
    seconds = min(timeit.repeat(lambda: with_list(values), number=1, repeat=5))
    each = seconds * 1e9 / looks
    print(f"{count:7,} {looks:12,} {seconds * 1000:10.2f} {each:18.1f}")

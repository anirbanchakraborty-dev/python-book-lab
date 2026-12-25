"""Times a list and a set for growing inputs without a repeated value."""

import datetime
import platform
import timeit

from repeats import with_list, with_set


def milliseconds(function, values):
    """Return the shortest of five runs."""
    times = timeit.repeat(lambda: function(values), number=1, repeat=5)
    return min(times) * 1000


print(datetime.date.today(), "Python", platform.python_version())
print(platform.system(), platform.machine())
print()
print("  items   list, ms   growth   set, ms   growth")
before = None
for count in [1000, 2000, 4000, 8000]:
    values = list(range(count))
    slow = milliseconds(with_list, values)
    quick = milliseconds(with_set, values)
    if before is None:
        print(f"{count:7,} {slow:10.2f} {'':8} {quick:9.3f}")
    else:
        list_growth = f"x {slow / before[0]:.1f}"
        set_growth = f"x {quick / before[1]:.1f}"
        print(f"{count:7,} {slow:10.2f} {list_growth:>8} {quick:9.3f} {set_growth:>8}")
    before = slow, quick

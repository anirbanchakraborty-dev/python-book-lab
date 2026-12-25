"""Changes the one function that the profiler pointed at."""

import timeit


def slow_customers(lines):
    names = []
    for line in lines:
        name = line.split(",")[0]
        if name not in names:
            names.append(name)
    return names


def quick_customers(lines):
    """A dictionary keeps the first order too, and finds a name by its hash."""
    return list(dict.fromkeys(line.split(",")[0] for line in lines))


lines = [f"customer{number * 7 % 3000},{number % 90}" for number in range(6000)]
print("same names, same order:", slow_customers(lines) == quick_customers(lines))
for function in [slow_customers, quick_customers]:
    times = timeit.repeat(lambda: function(lines), number=1, repeat=5)
    print(f"{function.__name__}: {min(times) * 1000:.2f} ms")

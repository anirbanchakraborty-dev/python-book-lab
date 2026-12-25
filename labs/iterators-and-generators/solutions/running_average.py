"""Gives the average of all the values so far, after each new value."""


def running_average(values):
    total = 0
    for count, value in enumerate(values, start=1):
        total += value
        yield total / count


temperatures = [18, 21, 24, 17]
for value, average in zip(temperatures, running_average(temperatures)):
    print(f"after {value}, the average is {average}")
print("no values:", list(running_average([])))

def running_averages(numbers):
    """Return the average after each number in turn."""
    averages = []
    total = 0
    for number in numbers:
        total += number
        averages.append(total / (len(averages) + 1))
    return averages


assert running_averages([]) == []
assert running_averages([5]) == [5]
print(running_averages([12, 18, 15, 11]))

"""Two ways to go over the same values more than once."""

amounts = ["12", "30", "18"]

print("Keep them in a list")
numbers = [int(amount) for amount in amounts]
print("total:", sum(numbers))
print("how many:", len(numbers))
print("largest:", max(numbers))


def as_numbers():
    """Give a new generator at each call."""
    for amount in amounts:
        yield int(amount)


print("Or ask for a new generator each time")
print("total:", sum(as_numbers()))
print("largest:", max(as_numbers()))

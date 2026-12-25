"""Uses one generator twice, and the second pass finds nothing."""

amounts = ["12", "30", "18"]

numbers = (int(amount) for amount in amounts)
print("total:", sum(numbers))
print("how many:", len(list(numbers)))
print("largest:", max(numbers, default="none"))

"""Makes three functions in a loop, and all of them use the last value."""

multiply = []
for factor in [2, 3, 4]:
    multiply.append(lambda number: number * factor)

print("each times 10:", [function(10) for function in multiply])
print("factor is now", factor)

factor = 100
print("each times 10:", [function(10) for function in multiply])

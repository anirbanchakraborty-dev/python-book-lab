temperatures = [14, 16, 15, 15, 19, 21, 18]

warmer = 0
for position in range(1, len(temperatures)):
    if temperatures[position] > temperatures[position - 1]:
        warmer += 1

print("Warmer than the day before:", warmer)

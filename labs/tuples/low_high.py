def low_and_high(temperatures):
    """Return the lowest and the highest temperature together."""
    lowest = temperatures[0]
    highest = temperatures[0]
    for temperature in temperatures:
        if temperature < lowest:
            lowest = temperature
        if temperature > highest:
            highest = temperature
    return lowest, highest


week = [14, 11, 17, 19, 16, 9, 12]
print(low_and_high(week))

low, high = low_and_high(week)
print(f"From {low} to {high} degrees, a range of {high - low}.")

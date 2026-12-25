change = 70

# Repeat as long as the change is more than 0:
while change > 0:
    # Choose the largest coin that is not more than the change.
    if change >= 100:
        coin = 100
    elif change >= 50:
        coin = 50
    elif change >= 20:
        coin = 20
    else:
        coin = 10
    # Hand it out and subtract it from the change.
    change = change - coin
    print("coin", coin, "change", change)

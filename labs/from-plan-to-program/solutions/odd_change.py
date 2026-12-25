change = 15

while change > 0:
    if change >= 100:
        coin = 100
    elif change >= 50:
        coin = 50
    elif change >= 20:
        coin = 20
    else:
        coin = 10
    change = change - coin
    print("coin", coin, "change", change)

wrong = 0

for start in range(0, 200, 10):
    change = start
    given = 0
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
        given = given + coin
    if given != start:
        wrong = wrong + 1

print("Amounts with the wrong change:", wrong)

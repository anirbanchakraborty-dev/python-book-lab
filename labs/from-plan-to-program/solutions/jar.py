total = 0
large_coins = 0

while (answer := input("Coin, or Enter when empty: ")) != "":
    if answer == "10" or answer == "20" or answer == "50" or answer == "100":
        coin = int(answer)
        total = total + coin
        if coin >= 50:
            large_coins = large_coins + 1
        print("total", total, "large coins", large_coins)
    else:
        print("No such coin:", answer)

print("The jar holds", total, "with", large_coins, "large coins.")

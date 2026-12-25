price = 130
paid = 0
taken = ""

while paid < price:
    answer = input("Coin, or cancel: ")
    if answer == "cancel":
        print("Handed back:", taken if taken else "nothing")
        break
    if answer == "100" or answer == "50" or answer == "20" or answer == "10":
        paid = paid + int(answer)
        taken = taken + answer + " "
        print("paid", paid)
    else:
        print("In the tray:", answer)

if paid >= price:
    print("The drink drops.")
    change = paid - price
    while change >= 0:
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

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

# Drop the drink.
# Write down paid minus the price as the change.
# Give the change.

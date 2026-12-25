card = int(input("First card: "))
largest = card
smallest = card

while (answer := input("Next card, or Enter: ")) != "":
    card = int(answer)
    if card > largest:
        largest = card
    if card < smallest:
        smallest = card
    print("card", card, "largest", largest, "smallest", smallest)

print("Largest", largest, "and smallest", smallest)

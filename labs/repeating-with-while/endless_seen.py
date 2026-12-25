price = 240
saved = 0
weeks = 0

while saved < price:
    weeks = weeks + 1
    print("week", weeks, "saved", saved)
    if weeks == 5:
        break

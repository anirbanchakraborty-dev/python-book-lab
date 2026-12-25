lost_cards = {4471, 1208, 9035}

for card in [3310, 1208, 5002]:
    if card in lost_cards:
        print(card, "was reported lost")
    else:
        print(card, "may borrow")

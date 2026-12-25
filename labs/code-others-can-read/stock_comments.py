# This program works on the stock.
stock = {"nails": 40, "hooks": 3, "hinges": 0}

# loop over the stock
for name, count in stock.items():
    # A box holds 25, and the supplier sells whole boxes only.
    boxes = (60 - count + 24) // 25
    # check if boxes is greater than 0
    if boxes > 0:
        # print the name and the boxes
        print(name, boxes)

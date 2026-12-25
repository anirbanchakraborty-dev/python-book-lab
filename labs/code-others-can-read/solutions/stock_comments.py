WANTED = 60
BOX = 25  # the supplier sells whole boxes only

stock = {"nails": 40, "hooks": 3, "hinges": 0}

for name, count in stock.items():
    boxes = (WANTED - count + BOX - 1) // BOX  # rounded up
    if boxes > 0:
        print(name, boxes)

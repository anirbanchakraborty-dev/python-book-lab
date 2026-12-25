garden = []
for row_number in range(3):
    garden.append(["-"] * 4)

garden[1][2] = "T"
for row in garden:
    print(" ".join(row))

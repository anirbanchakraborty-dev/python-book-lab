import math

width = 5
height = 2.5
covers = 4  # square meters painted by one can
area = width * height
cans = math.ceil(area / covers)
print("Area:", area)
print("Cans:", cans)

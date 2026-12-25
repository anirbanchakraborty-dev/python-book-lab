left = 380

hundreds = left // 100
left = left % 100
fifties = left // 50
left = left % 50
twenties = left // 20
left = left % 20
tens = left // 10
left = left % 10

print("100:", hundreds)
print("50:", fifties)
print("20:", twenties)
print("10:", tens)
print("Left:", left)

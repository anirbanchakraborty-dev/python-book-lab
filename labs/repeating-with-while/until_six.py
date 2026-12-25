import random

random.seed(7)
rolls = 0
roll = 0

while roll != 6:
    roll = random.randint(1, 6)
    rolls += 1
    print("Rolled", roll)

print("A six after", rolls, "rolls")

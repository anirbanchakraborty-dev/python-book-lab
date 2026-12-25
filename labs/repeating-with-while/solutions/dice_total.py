import random

random.seed(3)
total = 0
rolls = 0

while total < 20:
    roll = random.randint(1, 6)
    total += roll
    rolls += 1
    print(f"Rolled {roll}, total {total}")

print(rolls, "rolls")

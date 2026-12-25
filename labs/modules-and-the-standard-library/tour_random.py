import random

random.seed(3)
print("die:   ", [random.randint(1, 6) for _ in range(8)])
print("choice:", random.choice(["red", "green", "blue"]))
print("sample:", random.sample(range(1, 50), k=5))

cards = ["ace", "king", "queen", "jack"]
random.shuffle(cards)
print("shuffle:", cards)

import random

names = ["Ana", "Bilal", "Chen", "Dora", "Emil", "Farah"]

random.seed(8)
random.shuffle(names)
half = len(names) // 2
print("Red: ", ", ".join(sorted(names[:half])))
print("Blue:", ", ".join(sorted(names[half:])))

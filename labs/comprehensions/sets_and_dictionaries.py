animals = ["otter", "owl", "bear", "badger", "ox"]

lengths = {animal: len(animal) for animal in animals}
print(lengths)

first_letters = {animal[0] for animal in animals}
print(sorted(first_letters))

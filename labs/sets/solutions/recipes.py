pancakes = {"flour", "milk", "eggs", "butter"}
omelette = {"eggs", "butter", "cheese"}
kitchen = {"flour", "eggs", "salt"}

print("In both recipes:", sorted(pancakes & omelette))
print("To buy for both:", sorted((pancakes | omelette) - kitchen))
print("Pancakes now:", pancakes <= kitchen)

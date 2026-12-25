class_list = {"Ana", "Ben", "Chidi", "Dora", "Emil"}
answered = ["Dora", "Ana", "Emil", "Ana", "Goran"]

print("Missing:", sorted(class_list - set(answered)))
print("Not on the list:", sorted(set(answered) - class_list))

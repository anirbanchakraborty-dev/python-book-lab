present = {"Ana", "Ben"}

present.add("Chidi")
print("add Chidi:  ", sorted(present))

present.add("Ben")
print("add Ben:    ", sorted(present))

present.remove("Ana")
print("remove Ana: ", sorted(present))

present.discard("Zoe")
print("discard Zoe:", sorted(present))

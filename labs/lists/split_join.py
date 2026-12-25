line = "bread, milk, eggs"
things = line.split(", ")
print(things)
print(" and ".join(things))

sentence = "  the   ferry leaves at nine "
print(sentence.split())
print(" ".join(sentence.split()))

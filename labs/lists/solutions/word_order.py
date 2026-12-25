sentence = "nine at leaves ferry the"

turned = []
for word in sentence.split():
    turned.insert(0, word)

print(" ".join(turned))

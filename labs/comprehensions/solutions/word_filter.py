words = ["noon", "river", "level", "cat", "stream", "radar", "sea"]

print("Long:", [word for word in words if len(word) >= 5])
print("With an e:", [word for word in words if "e" in word])
print("Same both ways:", [word for word in words if word == word[::-1]])

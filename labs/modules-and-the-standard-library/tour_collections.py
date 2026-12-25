from collections import Counter, defaultdict

votes = ["tea", "juice", "tea", "water", "tea", "juice"]
counts = Counter(votes)
print(counts["tea"], counts["milk"])
print(counts.most_common(2))

by_letter = defaultdict(list)
for name in ["Ana", "Bilal", "Aiko", "Bea"]:
    by_letter[name[0]].append(name)
print(dict(by_letter))

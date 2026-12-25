from tabulate import tabulate

scores = {"Mira": 41, "Omar": 57, "Ana": 49}
rows = sorted(scores.items(), key=lambda pair: pair[1], reverse=True)
print(tabulate(rows, headers=["player", "points"], showindex=range(1, 4)))

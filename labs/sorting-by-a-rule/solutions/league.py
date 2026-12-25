teams = [("Reds", 41), ("Blues", 56), ("Greens", 41), ("Golds", 60)]

ranked = sorted(teams, key=lambda team: (-team[1], team[0]))
for name, points in ranked:
    print(f"{name:<7}{points:>3}")

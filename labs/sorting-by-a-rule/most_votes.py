votes = {"park": 14, "pool": 31, "cinema": 22}

ranked = sorted(votes.items(), key=lambda pair: pair[1], reverse=True)
for place, count in ranked:
    print(f"{place:<7}{count:>3}")

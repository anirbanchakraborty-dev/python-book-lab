runners = [("Sana", 754), ("Tom", 698), ("Ines", 731), ("Raj", 689)]

ranked = sorted(runners, key=lambda runner: runner[1])
print(ranked)

print(sorted(["pear", "fig", "banana", "plum"], key=len))

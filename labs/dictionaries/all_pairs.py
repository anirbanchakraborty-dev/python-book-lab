heights = {"Everest": 8849, "Denali": 6190, "Elbrus": 5642}

for mountain in heights:
    print(mountain)

print()
for mountain, height in heights.items():
    print(f"{mountain:<9}{height:>5} m")

print()
print(list(heights.keys()))
print(list(heights.values()))
print(max(heights.values()))

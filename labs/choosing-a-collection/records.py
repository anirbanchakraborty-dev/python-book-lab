plants = [
    {"name": "fern", "days": 3, "place": "hall"},
    {"name": "cactus", "days": 21, "place": "desk"},
    {"name": "basil", "days": 1, "place": "kitchen"},
]

for plant in sorted(plants, key=lambda plant: plant["days"]):
    print(f"{plant['name']:<7}{plant['days']:>3}  {plant['place']}")

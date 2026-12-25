from tabulate import tabulate

rows = [
    {"boat": "Heron", "seats": 6},
    {"boat": "Little Tern", "seats": 12},
]
for style in ["plain", "github", "grid"]:
    print(tabulate(rows, headers="keys", tablefmt=style))
    print()

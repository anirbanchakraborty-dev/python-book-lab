import json

recipe = {
    "title": "Crème for four",
    "minutes": 25,
    "steps": ["Warm the milk.", "Stir in the eggs."],
    "tested": True,
    "source": None,
}

with open("creme.json", "w", encoding="utf-8") as file:
    json.dump(recipe, file, indent=2, ensure_ascii=False)

with open("creme.json", encoding="utf-8") as file:
    print(file.read())

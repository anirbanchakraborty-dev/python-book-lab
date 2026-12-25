import json

settings = {"player": "Mira", "sound": True}
with open("settings.json", "w", encoding="utf-8") as file:
    json.dump(settings, file)

with open("settings.json", encoding="utf-8") as file:
    text = file.read()
print(text)
print(json.loads(text) == settings)

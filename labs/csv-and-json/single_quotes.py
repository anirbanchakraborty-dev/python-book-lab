import json

settings = {"player": "Mira", "sound": True}
with open("settings.json", "w", encoding="utf-8") as file:
    file.write(str(settings))

with open("settings.json", encoding="utf-8") as file:
    text = file.read()
print(text)

try:
    json.loads(text)
except json.JSONDecodeError as error:
    print("JSONDecodeError:", error)

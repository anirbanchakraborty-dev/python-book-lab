import json

text = json.dumps({"name": "Mira", "scores": [12, 9]})
print(text)
print(type(text))

again = json.loads(text)
print(again["scores"][0] + 1)

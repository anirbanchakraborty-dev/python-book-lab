import tomllib
from pathlib import Path

settings = tomllib.loads(Path("game.toml").read_text(encoding="utf-8"))
print(settings["title"], settings["tries"], settings["hints"])
print(max(settings["levels"]))
print(settings["released"].year)
print(settings["player"]["name"])

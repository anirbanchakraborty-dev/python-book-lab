from pathlib import Path

print(Path("catalog.json").read_text(encoding="utf-8"), end="")

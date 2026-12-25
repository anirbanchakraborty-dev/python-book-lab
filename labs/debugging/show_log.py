from pathlib import Path

print(Path("import.log").read_text(encoding="utf-8"), end="")

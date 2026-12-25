from pathlib import Path

for path in sorted(Path("letters").iterdir()):
    words = len(path.read_text(encoding="utf-8").split())
    print(f"{path.name:<16}{path.suffix:<6}{words:>3} words")

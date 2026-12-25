from pathlib import Path

Path("catalog.json").write_text('{"members": [', encoding="utf-8")
print("Half a catalog is written.")

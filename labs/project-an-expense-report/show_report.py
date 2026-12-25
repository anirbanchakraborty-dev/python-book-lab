from pathlib import Path

lines = Path("report.txt").read_text(encoding="utf-8").splitlines()
print("The saved report has", len(lines), "lines and starts with", lines[0])

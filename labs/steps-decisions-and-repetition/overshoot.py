"""Adds 3 until the total is exactly 10, and gives up after six rounds."""

total = 0
for number in range(6):
    total = total + 3
    print("round", number + 1, "total", total, "is it 10?", "yes" if total == 10 else "no")

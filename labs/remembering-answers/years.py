"""Works out how long the plain function would take, without running it."""

from tables import show

SPEED = 10_000_000  # calls in one second, a round number to reckon with
YEAR = 365 * 24 * 60 * 60

calls = [1, 1]
for n in range(2, 101):
    calls.append(1 + calls[n - 1] + calls[n - 2])

rows = []
for n in [30, 50, 70, 90]:
    seconds = calls[n] / SPEED
    if seconds < 60:
        time = f"{seconds:.1f} seconds"
    elif seconds < YEAR:
        time = f"{seconds / 3600:,.1f} hours"
    else:
        time = f"{seconds / YEAR:,.0f} years"
    rows.append([n, f"{calls[n]:,}", time, n + 1])
show(["n", "Calls", "At 10 million calls a second", "Different questions"], rows)

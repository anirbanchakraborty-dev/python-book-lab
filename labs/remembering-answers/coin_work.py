"""Counts the work of the coin problem with and without a table."""

from tables import show

COINS = [1, 3, 4]


def calls_without(amount):
    """Return the fewest coins, and the calls made when nothing is kept."""
    if amount == 0:
        return 0, 1
    fewest = amount
    calls = 1
    for coin in COINS:
        if coin <= amount:
            count, more = calls_without(amount - coin)
            fewest = min(fewest, count + 1)
            calls += more
    return fewest, calls


def tries_with(amount):
    """Return the fewest coins, and the coins tried while filling a table."""
    fewest = [0]
    tries = 0
    for part in range(1, amount + 1):
        counts = []
        for coin in COINS:
            tries += 1
            if coin <= part:
                counts.append(fewest[part - coin] + 1)
        fewest.append(min(counts))
    return fewest[amount], tries


rows = []
for amount in [6, 12, 18, 24, 30]:
    first, calls = calls_without(amount)
    second, tries = tries_with(amount)
    assert first == second
    rows.append([amount, first, f"{calls:,}", tries])
show(
    ["Amount", "Fewest coins", "Calls, nothing kept", "Coins tried for the table"], rows
)

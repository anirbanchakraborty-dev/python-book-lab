"""Tests which sets of three coins can be trusted to the greedy way."""

import sys
from itertools import combinations
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from change import greedy_change  # noqa: E402
from every_change import fewest_coins  # noqa: E402


def first_wrong(coins, highest):
    """Return the first amount with too many coins, or None."""
    for amount in range(1, highest + 1):
        if len(greedy_change(amount, coins)) > len(fewest_coins(amount, coins)):
            return amount
    return None


trusted = []
for larger in combinations(range(2, 8), 2):
    coins = [1, *larger]
    amount = first_wrong(coins, 40)
    if amount is None:
        trusted.append(coins)
    else:
        fewest = fewest_coins(amount, coins)
        print(f"{coins}: {amount} is {greedy_change(amount, coins)}, better {fewest}")
print("nothing wrong up to 40:", *trusted)

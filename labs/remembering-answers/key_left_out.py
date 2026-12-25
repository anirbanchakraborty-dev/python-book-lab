"""Stores each answer under the amount alone, and leaves out the coins."""

answers = {}


def fewest(amount, coins):
    """Return the fewest coins for an amount. Coins of 1 are always there."""
    if amount == 0:
        return 0
    if amount not in answers:
        counts = [fewest(amount - coin, coins) for coin in coins if coin <= amount]
        answers[amount] = min(counts) + 1
    return answers[amount]


print("6 from coins of 1, 3 and 4:", fewest(6, (1, 3, 4)))
print("6 from coins of 1 and 5:", fewest(6, (1, 5)))
print("6 from coins of 1 and 6:", fewest(6, (1, 6)))
print("6 from coins of 1:", fewest(6, (1,)))
answers.clear()
print("6 from coins of 1, asked first:", fewest(6, (1,)))

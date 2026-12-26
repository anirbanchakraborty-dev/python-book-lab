"""Keeps an old name for a while, with a warning for whoever uses it."""

import warnings


def largest_card(cards):
    """Return the largest number on the cards."""
    return max(cards)


def biggest(cards):
    """Return the largest number on the cards. Use largest_card() instead."""
    warnings.warn(
        "biggest() is now called largest_card()", DeprecationWarning, stacklevel=2
    )
    return largest_card(cards)


print("largest:", largest_card([5, 8, 2, 9, 4]))
print("largest:", biggest([5, 8, 2, 9, 4]))

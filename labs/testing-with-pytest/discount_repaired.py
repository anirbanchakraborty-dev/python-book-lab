def reduced(price: float, percent: float) -> float:
    """Return a price with a discount taken off."""
    return price * (100 - percent) / 100

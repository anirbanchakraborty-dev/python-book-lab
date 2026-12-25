def add_score(name, score, scores=None):
    """Add a score to a table, or to a new one, and return the table."""
    if scores is None:
        scores = {}
    scores[name] = score
    return scores


darts = add_score("Lena", 40)
bowls = add_score("Tariq", 12)
print("Darts:", darts)
print("Bowls:", bowls)

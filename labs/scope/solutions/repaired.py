def add_points(score, points):
    """Return a score with some points added."""
    return score + points


score = 0
score = add_points(score, 10)
score = add_points(score, 5)
print("Score:", score)

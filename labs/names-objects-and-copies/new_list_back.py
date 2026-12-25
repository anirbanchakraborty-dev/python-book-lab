def with_rest(plan):
    """Return a new list with a rest added, and leave the old one alone."""
    return plan + ["rest"]


monday = ["swim"]
tuesday = with_rest(monday)
print(monday)
print(tuesday)

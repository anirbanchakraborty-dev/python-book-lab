def add_rest(plan):
    """Add a rest to the list that was passed in."""
    plan.append("rest")


def start_again(plan):
    """Give the name plan a new list, which the caller never sees."""
    plan = ["sleep"]
    print("inside:", plan)


monday = ["swim"]
add_rest(monday)
print("after add_rest:", monday)

start_again(monday)
print("after start_again:", monday)

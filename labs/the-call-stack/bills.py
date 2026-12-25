def share(total, people):
    """Return what each person pays, in whole dollars."""
    return total // people


def lunch_share(people):
    """Return each person's part of the lunch."""
    return share(60, people)


def day_share(people):
    """Return each person's part of a day, where two do not stay for dinner."""
    lunch = lunch_share(people)
    dinner = share(90, people - 2)
    return lunch + dinner


people = int(input("People: "))
print("Each pays", day_share(people))

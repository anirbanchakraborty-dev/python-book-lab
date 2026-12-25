def best_three(points):
    """Return the three highest numbers of points."""
    points.sort(reverse=True)
    return points[:3]


by_day = [12, 30, 7, 25, 18]
print("Best three:", best_three(by_day))
print("First day:", by_day[0])

def blocks_between(start, end):
    """Return how many blocks a walk takes along the streets."""
    start_x, start_y = start
    end_x, end_y = end
    across = max(start_x, end_x) - min(start_x, end_x)
    along = max(start_y, end_y) - min(start_y, end_y)
    return across + along


home = (2, 1)
school = (5, 3)
library = (0, 4)

assert blocks_between(home, home) == 0
assert blocks_between(home, school) == blocks_between(school, home)
print("Home to school:", blocks_between(home, school))
print("School to library:", blocks_between(school, library))

"""Checks a drawing of the references to two lists."""

from sys import getrefcount


def show(step):
    # Two are taken off: the argument of getrefcount, and the dictionary below.
    counts = [getrefcount(watched["inner"]), getrefcount(watched["outer"])]
    print(f"{step:24} inner {counts[0] - 2}, outer {counts[1] - 2}")


watched = {"inner": ["tea"]}
inner = watched["inner"]
watched["outer"] = [inner, inner]
outer = watched["outer"]

show("at the start")
other = outer
show("other = outer")
pair = (inner, outer)
show("pair = (inner, outer)")
outer.pop()
show("outer.pop()")
del inner
show("del inner")
other = pair = None
show("other = pair = None")

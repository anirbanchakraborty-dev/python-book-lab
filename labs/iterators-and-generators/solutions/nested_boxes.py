"""Gives every item in lists that lie inside other lists."""


def unpacked(box):
    for item in box:
        if isinstance(item, list):
            yield from unpacked(item)
        else:
            yield item


box = ["lamp", ["cup", ["ring", "coin"]], [], "book"]
print(list(unpacked(box)))

things = unpacked(box)
print("the first three:", next(things), next(things), next(things))

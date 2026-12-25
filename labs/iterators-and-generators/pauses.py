"""Shows when a generator runs and when it waits."""


def boil_eggs():
    print("    put the first egg in")
    yield "egg 1"
    print("    put the second egg in")
    yield "egg 2"
    print("    turn the water off")


eggs = boil_eggs()
print("called, and nothing has run yet:", type(eggs).__name__)
print("next() gives", next(eggs))
print("the function waits at its first yield")
print("next() gives", next(eggs))
print("the function waits at its second yield")
print("next() gives", next(eggs, "nothing, the function has ended"))

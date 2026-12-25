"""One manager, entered again and again, that sets text further in."""


class Outline:
    def __init__(self):
        self.depth = 0

    def __enter__(self):
        self.depth += 1
        return self

    def __exit__(self, kind, error, trace):
        self.depth -= 1

    def line(self, text):
        print("    " * self.depth + text)


outline = Outline()
outline.line("Trip")
with outline:
    outline.line("Monday")
    with outline:
        outline.line("train at 9:00")
        outline.line("museum")
    outline.line("Tuesday")
outline.line("Packing list")

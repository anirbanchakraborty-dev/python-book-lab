"""Undoes and repeats typing with two stacks."""


class Editor:
    """A line of text that remembers how it looked before each change."""

    def __init__(self):
        self.text = ""
        self._earlier = []
        self._later = []

    def write(self, words):
        """Add words at the end. What was undone can no longer be repeated."""
        self._earlier.append(self.text)
        self._later.clear()
        self.text = self.text + words

    def undo(self):
        """Go back one change, if there is one."""
        if self._earlier:
            self._later.append(self.text)
            self.text = self._earlier.pop()

    def redo(self):
        """Repeat the change that was undone last, if there is one."""
        if self._later:
            self._earlier.append(self.text)
            self.text = self._later.pop()


page = Editor()
keys = ["Dear ", "Anna", "undo", "Omar", "undo", "undo", "undo", "redo", "redo", "redo"]
for step in keys:
    if step == "undo":
        page.undo()
    elif step == "redo":
        page.redo()
    else:
        page.write(step)
    print(f"{step:6} {page.text!r}")

"""Shows what a t-string keeps. Needs Python 3.14 or newer."""

from string.templatelib import Interpolation

name = "<b>Anna</b>"
page = t"<p>Hello, {name}!</p>"
print(type(page).__name__)
for part in page:
    if isinstance(part, Interpolation):
        print("value:", repr(part.value), "from", part.expression)
    else:
        print("text: ", repr(part))

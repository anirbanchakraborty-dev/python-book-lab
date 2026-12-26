"""Makes HTML from a t-string and escapes every value. Needs Python 3.14."""

from html import escape
from string.templatelib import Interpolation, Template


class Safe(str):
    """Text that is HTML already and is not escaped again."""


def render(template):
    """Return the page, with the values made harmless."""
    if not isinstance(template, Template):
        raise TypeError("render() needs a t-string, such as t'<p>{name}</p>'")
    pieces = []
    for part in template:
        if isinstance(part, Interpolation):
            pieces.append(as_html(part))
        else:
            pieces.append(part)
    return Safe("".join(pieces))


def as_html(part):
    """Return the HTML for one value, or for each value of a list."""
    if part.conversion or part.format_spec:
        raise ValueError(f"render() takes {part.expression} without ! and :")
    value = part.value
    if isinstance(value, Template):
        return render(value)
    if isinstance(value, Safe):
        return value
    if isinstance(value, list):
        return "".join(render(t"{item}") for item in value)
    return escape(str(value))


if __name__ == "__main__":
    name = "<b>Anna</b>"
    print(render(t"<p>{name}</p>"))
    try:
        render(f"<p>{name}</p>")
    except TypeError as error:
        print("TypeError:", error)

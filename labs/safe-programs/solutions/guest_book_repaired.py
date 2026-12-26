"""Escapes every piece of typed text on its way into the page."""

from html import escape


def page(messages):
    lines = [
        f'<li title="{escape(name)}">{escape(text)}</li>' for name, text in messages
    ]
    return "\n".join(["<ul>", *lines, "</ul>"])


print(
    page(
        [
            ("Anna", "Lovely tea."),
            ("Omar", "<h1>CLOSED TODAY</h1>"),
            ('Maya" hidden="', "Nobody can see this line."),
        ]
    )
)

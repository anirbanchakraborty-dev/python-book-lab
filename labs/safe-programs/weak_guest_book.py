"""Exercise: puts guests' messages into a page. What is weak?"""


def page(messages):
    lines = [f'<li title="{name}">{text}</li>' for name, text in messages]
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

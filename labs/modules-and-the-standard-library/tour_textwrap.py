import textwrap

notice = (
    "The harbor office is closed on Friday. Boats that need water or fuel "
    "are asked to come on Thursday before noon."
)
print(textwrap.fill(notice, width=40))
print()
print(textwrap.indent(textwrap.fill(notice, width=36), "  > "))
print()
print(textwrap.shorten(notice, width=40, placeholder="..."))

"""Shows the five signs that html.escape() replaces."""

from html import escape, unescape

for sign in "&<>\"'":
    print(sign, "becomes", escape(sign))

typed = "Tea & <b>cake</b>"
print(escape(typed))
print("twice:", escape(escape(typed)))
print("back again:", unescape(escape(typed)) == typed)

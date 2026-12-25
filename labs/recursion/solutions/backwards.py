def backwards(text):
    """Return a text with its characters in the opposite order."""
    if text == "":
        return ""
    return backwards(text[1:]) + text[0]


print(backwards("stack"))
print(backwards("a"))
print(backwards("") == "")
print(backwards("stack") == "stack"[::-1])

def looks_whole(text):
    """Say whether a test of the characters accepts the text."""
    return text.isdigit()


def is_whole(text):
    """Say whether int() accepts the text."""
    try:
        int(text)
    except ValueError:
        return False
    return True


print("text   isdigit()  int()")
for text in ["42", "-5", " 7", "4²", "six"]:
    print(f"{text:<7}{str(looks_whole(text)):<11}{is_whole(text)}")

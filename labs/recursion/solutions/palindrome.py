def is_palindrome(text):
    """Return whether a text reads the same in both directions."""
    if len(text) < 2:
        return True
    if text[0] != text[-1]:
        return False
    return is_palindrome(text[1:-1])


print(is_palindrome("level"))
print(is_palindrome("noon"))
print(is_palindrome("lever"))
print(is_palindrome("Never odd or even".lower().replace(" ", "")))

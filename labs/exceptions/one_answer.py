def share(total, people):
    """Return what each person pays, or None if it cannot be worked out."""
    try:
        return float(total) / int(people)
    except (ValueError, ZeroDivisionError):
        return None


print(share("60", "4"))
print(share("60", "four"))
print(share("60", "0"))

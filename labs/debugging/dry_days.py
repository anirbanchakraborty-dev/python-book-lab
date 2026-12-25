def longest_dry_spell(rain: list[float]) -> int:
    """Return the length of the longest run of days without rain."""
    longest = 0
    current = 0
    for amount in rain:
        if amount == 0:
            current += 1
        else:
            longest = max(longest, current)
            current = 0
    return longest


APRIL = [0, 3.2, 0, 0, 1.1, 0, 0, 0, 4.8, 2.0, 0, 0, 0.4, 0, 0]
APRIL += [7.5, 0, 0, 0, 0.9, 0, 2.2, 1.6, 0, 0, 0, 0, 0, 0, 0]

if __name__ == "__main__":
    print("Days:", len(APRIL))
    print("Longest dry spell:", longest_dry_spell(APRIL))

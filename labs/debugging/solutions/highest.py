def highest(temperatures: list[int]) -> int:
    """Return the highest temperature."""
    best = temperatures[0]
    for temperature in temperatures:
        if temperature > best:
            best = temperature
    return best


if __name__ == "__main__":
    print(highest([12, 15, 11]))
    print(highest([-8, -3, -5]))

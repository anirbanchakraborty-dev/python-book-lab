def read_scores(text: str) -> dict[str, int]:
    """Return the scores in a text such as Mei=7,Leo=9."""
    scores = {}
    for part in text.split(","):
        name, score = part.split("=")
        scores[name] = int(score)
    return scores


print(read_scores("Mei=7,Leo=9"))
print(read_scores("Anna=8"))

import json
import sys


def read_scores(text, scores={}):
    """Add the scores in a text such as Mei=7,Leo=9 to a dictionary."""
    for part in text.split(","):
        name, score = part.split("=")
        scores[name] = int(score)
    if scores == None:
        print("There are no scores in", txt)
    return scores


print(read_scores("Mei=7,Leo=9"))
print(read_scores("Anna=8"))

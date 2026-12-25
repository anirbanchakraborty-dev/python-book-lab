"""Predicts which of two functions notices a later change."""


def make_greetings(word):
    def late():
        return word + " Anna"

    def early(kept=word):
        return kept + " Anna"

    word = word + ","
    return late, early


late, early = make_greetings("Hello")
print("late: ", late())
print("early:", early())

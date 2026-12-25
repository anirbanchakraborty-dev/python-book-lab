"""Runs the wrong methods of the exercise on a case that breaks each."""


def all_the_same(cards):
    return "yes" if cards[0] == cards[-1] else "no"


def second_largest(cards):
    largest = cards[0]
    second = cards[0]
    for card in cards[1:]:
        if card > largest:
            second = largest
            largest = card
    return second


def smallest(cards):
    lowest = 100
    for card in cards:
        if card < lowest:
            lowest = card
    return lowest


print("all the same?", all_the_same([4, 4, 4]), all_the_same([4, 7, 4]))
print("second largest:", second_largest([3, 5, 8]), second_largest([8, 3, 5]))
print("smallest:", smallest([12, 7, 30]), smallest([250, 180]))

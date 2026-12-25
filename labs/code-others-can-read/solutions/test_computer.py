import pytest

from computer import middle, narrow


@pytest.mark.parametrize(
    "answer, left",
    [("low", (51, 100)), ("high", (1, 49)), ("right", (50, 50))],
)
def test_answer_narrows_the_range(answer, left):
    assert narrow(1, 100, answer) == left


def test_every_number_is_found_within_seven_guesses():
    for number in range(1, 101):
        low, high = 1, 100
        tries = 1
        while (guess := middle(low, high)) != number:
            low, high = narrow(low, high, "low" if guess < number else "high")
            tries += 1
        assert tries <= 7

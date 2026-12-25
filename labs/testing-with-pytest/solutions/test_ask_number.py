from ask_number import ask_number


def test_question_is_asked_again(monkeypatch):
    answers = ["six", "", "6"]
    monkeypatch.setattr("builtins.input", lambda question: answers.pop(0))
    assert ask_number("How many guests? ") == 6
    assert answers == []

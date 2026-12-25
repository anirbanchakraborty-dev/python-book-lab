import umbrella


def test_rain_is_likely(monkeypatch):
    monkeypatch.setattr(umbrella, "chance_of_rain", lambda: 80)
    assert umbrella.advice() == "Take an umbrella."


def test_rain_is_unlikely(monkeypatch):
    monkeypatch.setattr(umbrella, "chance_of_rain", lambda: 10)
    assert umbrella.advice() == "Leave the umbrella at home."


def test_half_counts_as_likely(monkeypatch):
    monkeypatch.setattr(umbrella, "chance_of_rain", lambda: 50)
    assert umbrella.advice() == "Take an umbrella."

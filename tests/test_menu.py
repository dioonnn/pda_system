import pytest

def test_add_food_valid(monkeypatch):
    answers = iter(["Pizza Margherita", "12.50", "1", "1", "yes", "no"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    result = add_food()
    assert result == ("Pizza Margherita" , 12.50, "food", "vegan", "yes", "no", "high")
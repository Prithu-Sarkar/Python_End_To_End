from typing import TypedDict

import pytest


class User(TypedDict):
    name: str
    age: int


def make_user(raw: dict) -> User:
    name, age = raw.get("name"), raw.get("age")
    if not isinstance(name, str) or not name:
        raise ValueError("invalid name")
    if not isinstance(age, int) or age < 0:
        raise ValueError("invalid age")
    return {"name": name, "age": age}


def test_valid():
    assert make_user({"name": "Asha", "age": 30}) == {"name": "Asha", "age": 30}


@pytest.mark.parametrize("raw", [{}, {"name": "", "age": 5}, {"name": "A", "age": -1}, {"name": "A", "age": "5"}])
def test_invalid(raw):
    with pytest.raises(ValueError):
        make_user(raw)

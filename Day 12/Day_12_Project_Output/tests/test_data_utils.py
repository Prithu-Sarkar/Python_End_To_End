import logging

import pytest

from src.data_utils import clean_text, count_words, fill_missing, read_column


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("Hello", "hello"),
        ("  Data   Science ", "data science"),
        ("A\tB\nC", "a b c"),
        ("", ""),
        ("   ", ""),
    ],
)
def test_clean_text(raw, expected):
    assert clean_text(raw) == expected


@pytest.mark.parametrize("bad", [None, 5, ["a"]])
def test_clean_text_invalid(bad):
    with pytest.raises(TypeError):
        clean_text(bad)


def test_count_words():
    assert count_words("AI ai ML") == {"ai": 2, "ml": 1}
    assert count_words("") == {}


def test_fill_missing(caplog):
    with caplog.at_level(logging.INFO):
        assert fill_missing([1, None, 0]) == [1, 0.0, 0]
    assert "Filled 1 missing values" in caplog.text


def test_fill_missing_empty():
    assert fill_missing([]) == []


def test_read_column(tmp_path):
    path = tmp_path / "people.csv"
    path.write_text("name,city\nAsha,Pune\nRavi,Delhi\n", encoding="utf-8")
    assert read_column(path, "city") == ["Pune", "Delhi"]
    with pytest.raises(KeyError):
        read_column(path, "age")

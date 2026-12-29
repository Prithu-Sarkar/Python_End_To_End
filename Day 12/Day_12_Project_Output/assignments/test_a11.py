from typing import Protocol


class SpamModel(Protocol):
    def is_spam(self, text: str) -> bool: ...


class FakeModel:
    def is_spam(self, text: str) -> bool:
        return "money" in text


def count_spam(model: SpamModel, texts: list[str]) -> int:
    return sum(model.is_spam(text) for text in texts)


def test_count_spam():
    assert count_spam(FakeModel(), ["win money", "hello"]) == 1


def test_no_texts():
    assert count_spam(FakeModel(), []) == 0

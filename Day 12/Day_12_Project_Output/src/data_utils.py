"""Small data-cleaning helpers."""

import csv
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def clean_text(text: str) -> str:
    """Lowercase text and remove extra spaces."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return " ".join(text.lower().split())


def count_words(text: str) -> dict[str, int]:
    """Return how often each word appears."""
    counts: dict[str, int] = {}
    for word in clean_text(text).split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def fill_missing(values: list[float | None], default: float = 0.0) -> list[float]:
    """Replace None with a default value."""
    filled = [default if v is None else v for v in values]
    logger.info("Filled %d missing values", values.count(None))
    return filled


def read_column(path: Path, column: str) -> list[str]:
    """Return one column from a CSV file.

    Raises:
        KeyError: If the column does not exist.
    """
    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if column not in (reader.fieldnames or []):
            raise KeyError(f"missing column: {column}")
        return [row[column] for row in reader]

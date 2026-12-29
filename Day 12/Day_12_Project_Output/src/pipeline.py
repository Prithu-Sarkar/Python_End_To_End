from pathlib import Path

from src.stats_utils import average


def clean_numbers(lines: list[str]) -> list[float]:
    """Convert text lines to numbers and skip blank lines."""
    return [float(line) for line in lines if line.strip()]


def report_from_file(path: Path) -> str:
    """Read numbers from a file and return a short report."""
    numbers = clean_numbers(path.read_text().splitlines())
    return f"count={len(numbers)} average={average(numbers):.2f}"

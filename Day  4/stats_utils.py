"""Small, reusable descriptive statistics functions."""


def _validate(values: list) -> None:
    """Raise an error unless values is a non-empty collection of numbers."""
    if not values:
        raise ValueError("values must not be empty")
    for v in values:
        # bool is a kind of int in Python, so reject it explicitly
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise TypeError(f"not a number: {v!r}")


def mean(values: list) -> float:
    """Return the arithmetic mean."""
    _validate(values)
    return sum(values) / len(values)


def median(values: list) -> float:
    """Return the middle value of the sorted data."""
    _validate(values)
    ordered = sorted(values)
    mid = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2


def modes(values: list) -> list:
    """Return all most frequent values, in order of first appearance."""
    _validate(values)
    counts = {}
    for v in values:
        counts[v] = counts.get(v, 0) + 1
    highest = max(counts.values())
    return [v for v, c in counts.items() if c == highest]


def value_range(values: list) -> float:
    """Return maximum minus minimum."""
    _validate(values)
    return max(values) - min(values)


def std_dev(values: list, *, sample: bool = False) -> float:
    """Return the population (default) or sample standard deviation."""
    _validate(values)
    if sample and len(values) < 2:
        raise ValueError("sample standard deviation needs at least 2 values")
    avg = mean(values)
    squared = sum((v - avg) ** 2 for v in values)
    divisor = len(values) - 1 if sample else len(values)
    return (squared / divisor) ** 0.5


def describe(values: list) -> dict:
    """Return the main statistics in one dictionary."""
    return {
        "count": len(values),
        "mean": mean(values),
        "median": median(values),
        "modes": modes(values),
        "range": value_range(values),
        "std_dev": std_dev(values),
    }

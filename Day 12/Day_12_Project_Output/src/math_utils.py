def safe_divide(a: float, b: float) -> float:
    """Return a / b. Raise ZeroDivisionError if b is zero."""
    if b == 0:
        raise ZeroDivisionError("b must not be zero")
    return a / b

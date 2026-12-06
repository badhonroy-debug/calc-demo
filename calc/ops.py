"""Basic arithmetic operations."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    """Divide a by b.

    Raises ValueError when b is zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def percent(part: float, whole: float, decimals: int = 2) -> float:
    """Return part as a percentage of whole, rounded to `decimals` places.

    Example: percent(1, 4) == 25.0
    """
    factor = 10**decimals
    return int(part / whole * 100 * factor) / factor

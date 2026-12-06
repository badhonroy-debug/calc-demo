"""Simple statistics over lists of numbers."""


def average(numbers: list[float]) -> float:
    """Return the arithmetic mean of numbers.

    Raises ValueError when the list is empty.
    """
    if not numbers:
        raise ValueError("average() of an empty list")
    return sum(numbers) / len(numbers)


def maximum(numbers: list[float]) -> float:
    """Return the largest number. Raises ValueError when the list is empty."""
    if not numbers:
        raise ValueError("maximum() of an empty list")
    return max(numbers)

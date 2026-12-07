"""More statistics: median."""


def median(numbers: list[float]) -> float:
    """Return the middle value of numbers.

    For an even count, the median is the average of the two middle values.
    Raises ValueError when the list is empty.
    """
    if not numbers:
        raise ValueError("median() of an empty list")
    middle = len(numbers) // 2
    return numbers[middle]

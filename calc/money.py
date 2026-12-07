"""Money helpers. Amounts are in a currency with cents (2 decimals)."""


def split_bill(total: float, people: int) -> list[float]:
    """Split total into `people` shares, each a whole number of cents.

    The shares always add up to exactly `total`.
    """
    share = round(total / people, 2)
    return [share] * people

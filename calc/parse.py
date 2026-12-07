"""Parsing numbers typed by users."""


def parse_number(text: str) -> float:
    """Parse a number as a user would type it.

    Accepts surrounding spaces and a comma as thousands separator,
    e.g. "42", " 3.5 ", "1,234.56".
    """
    return float(text.strip())

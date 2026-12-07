from calc import parse_number


def test_parse_plain():
    assert parse_number("42") == 42.0
    assert parse_number(" 3.5 ") == 3.5

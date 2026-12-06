from calc import add, divide, multiply, percent, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(10, 4) == 6


def test_multiply():
    assert multiply(3, 4) == 12


def test_divide():
    assert divide(10, 4) == 2.5


def test_divide_by_zero_raises_value_error():
    import pytest

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(5, 0)


def test_percent_exact():
    assert percent(1, 4) == 25.0
    assert percent(1, 2) == 50.0

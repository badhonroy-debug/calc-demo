import pytest

from calc import average, maximum


def test_average():
    assert average([1, 2, 3, 4]) == 2.5


def test_maximum():
    assert maximum([3, 9, 2]) == 9


def test_average_empty():
    with pytest.raises(ValueError):
        average([])


def test_maximum_empty():
    with pytest.raises(ValueError):
        maximum([])

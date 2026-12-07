from calc import split_bill


def test_split_bill_even():
    assert split_bill(100, 4) == [25.0, 25.0, 25.0, 25.0]

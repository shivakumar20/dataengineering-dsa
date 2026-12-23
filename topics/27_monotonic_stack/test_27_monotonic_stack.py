import pytest


@pytest.mark.parametrize("args, expected", [
    (([2, 1, 5, 3],), [5, 5, -1, -1]),
    (([1, 3, 2, 4],), [3, 4, 4, -1]),
    (([5, 5],), [-1, -1]),
    (([],), []),
    (([5, 1, 3, 2, 4],), [-1, 3, 4, 4, -1]),
])
def test_next_greater(args, expected):
    from next_greater import next_greater

    assert next_greater(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([20, 22, 19, 18, 23],), [1, 3, 2, 1, 0]),
    (([30, 40, 50],), [1, 1, 0]),
    (([50, 50],), [0, 0]),
    (([73, 74, 75, 71, 69, 72, 76, 73],), [1, 1, 4, 2, 1, 1, 0, 0]),
])
def test_daily_temperatures(args, expected):
    from daily_temperatures import daily_temperatures

    assert daily_temperatures(*args) == expected


@pytest.mark.parametrize("prices, spans", [
    ([5, 3, 4, 6], [1, 1, 2, 4]),
    ([100, 80, 60, 70, 60, 75, 85], [1, 1, 1, 2, 1, 4, 6]),
    ([7, 7, 7], [1, 2, 3]),
])
def test_stock_spanner(prices, spans):
    from stock_spanner import StockSpanner

    spanner = StockSpanner()
    assert [spanner.next(price) for price in prices] == spans


@pytest.mark.parametrize("args, expected", [
    (('1432219', 3), '1219'),
    (('10200', 1), '200'),
    (('10', 2), '0'),
    (('112', 1), '11'),
    (('9876', 2), '76'),
])
def test_remove_k_digits(args, expected):
    from remove_k_digits import remove_k_digits

    assert remove_k_digits(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([2, 1, 5, 6, 2, 3],), 10),
    (([2, 4],), 4),
    (([1, 1],), 2),
    (([3],), 3),
    (([],), 0),
    (([4, 2, 0, 3, 2, 5],), 6),
])
def test_largest_rectangle(args, expected):
    from largest_rectangle import largest_rectangle

    assert largest_rectangle(*args) == expected

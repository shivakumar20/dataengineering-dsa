import pytest


@pytest.mark.parametrize("args, expected", [
    ((11,), 3),
    ((128,), 1),
    ((0,), 0),
    ((2147483647,), 31),
])
def test_count_ones(args, expected):
    from count_ones import count_ones

    assert count_ones(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([4, 1, 2, 1, 2],), 4),
    (([7],), 7),
    (([-1, 3, 3],), -1),
])
def test_single_number(args, expected):
    from single_number import single_number

    assert single_number(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 1, 3, 2, 5],), [3, 5]),
    (([-1, 0],), [-1, 0]),
    (([4, 4, 9, 6],), [6, 9]),
])
def test_two_single_numbers(args, expected):
    from two_single_numbers import two_single_numbers

    assert sorted(two_single_numbers(*args)) == sorted(expected)


@pytest.mark.parametrize("args, expected", [
    ((5,), [0, 1, 1, 2, 1, 2]),
    ((0,), [0]),
    ((8,), [0, 1, 1, 2, 1, 2, 2, 3, 1]),
])
def test_count_bits(args, expected):
    from count_bits import count_bits

    assert count_bits(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 3, 4, 8], [[0, 1], [1, 2], [0, 3], [3, 3]]), [2, 7, 14, 8]),
    (([5], [[0, 0]]), [5]),
    (([4, 8, 2, 10], [[2, 3], [1, 3], [0, 0]]), [8, 0, 4]),
])
def test_xor_queries(args, expected):
    from xor_queries import xor_queries

    assert xor_queries(*args) == expected


@pytest.mark.parametrize("x, n", [(2.0, 10), (2.1, 3), (2.0, -2), (5.0, 0), (-3.0, 5), (1.000001, 1_000_000)])
def test_fast_power(x, n):
    from fast_power import fast_power

    assert fast_power(x, n) == pytest.approx(x**n)


@pytest.mark.parametrize("args, expected", [
    ((10,), 4),
    ((0,), 0),
    ((2,), 0),
    ((3,), 1),
    ((1000,), 168),
])
def test_count_primes(args, expected):
    from count_primes import count_primes

    assert count_primes(*args) == expected

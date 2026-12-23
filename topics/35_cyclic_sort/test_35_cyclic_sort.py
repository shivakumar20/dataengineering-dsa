import pytest


@pytest.mark.parametrize("args, expected", [
    (([3, 1, 5, 4, 2],), [1, 2, 3, 4, 5]),
    (([2, 1],), [1, 2]),
    (([1],), [1]),
    (([],), []),
    (([1, 4, 3, 2],), [1, 2, 3, 4]),
    (([2, 3, 4, 1],), [1, 2, 3, 4]),
])
def test_cyclic_sort(args, expected):
    from cyclic_sort import cyclic_sort

    cyclic_sort(*args)
    assert args[0] == expected


@pytest.mark.parametrize("args, expected", [
    (([4, 3, 2, 7, 8, 2, 3, 1],), [2, 3]),
    (([1, 1, 2],), [1]),
    (([1],), []),
])
def test_find_all_duplicates(args, expected):
    from find_all_duplicates import find_all_duplicates

    assert sorted(find_all_duplicates(*args)) == sorted(expected)


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 2, 4],), [2, 3]),
    (([1, 1],), [1, 2]),
    (([2, 2],), [2, 1]),
    (([3, 2, 3, 4, 6, 5],), [3, 1]),
])
def test_set_mismatch(args, expected):
    from set_mismatch import set_mismatch

    assert set_mismatch(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([3, 4, -1, 1],), 2),
    (([1, 2, 0],), 3),
    (([7, 8, 9],), 1),
    (([1, 1],), 2),
    (([],), 1),
])
def test_first_missing_positive(args, expected):
    from first_missing_positive import first_missing_positive

    assert first_missing_positive(*args) == expected

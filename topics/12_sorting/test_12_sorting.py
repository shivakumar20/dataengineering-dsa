import pytest


@pytest.mark.parametrize("nums", [[3, 1, 2, 4], [1, 3], [2], [], [1, 2, 3, 4, 6]])
def test_sort_by_parity(nums):
    from sort_by_parity import sort_by_parity

    before = sorted(nums)
    sort_by_parity(nums)
    assert sorted(nums) == before
    flags = [n % 2 for n in nums]
    assert flags == sorted(flags)


@pytest.mark.parametrize("args, expected", [
    (([('Zoe', 90), ('Bob', 85), ('Amy', 90)],), [('Amy', 90), ('Zoe', 90), ('Bob', 85)]),
    (([],), []),
])
def test_rank_students(args, expected):
    from rank_students import rank_students

    assert rank_students(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([3, 30, 34, 5, 9],), '9534330'),
    (([0, 0],), '0'),
    (([10, 2],), '210'),
    (([0, 5],), '50'),
    (([121, 12],), '12121'),
])
def test_largest_number(args, expected):
    from largest_number import largest_number

    assert largest_number(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((['d1 8 1 5', 'a1 cold start', 'd2 3 6', 'a2 disk full'],), ['a1 cold start', 'a2 disk full', 'd1 8 1 5', 'd2 3 6']),
    ((['b act car', 'a act car'],), ['a act car', 'b act car']),
    ((['k2 zeta first', 'k9 alpha second', 'k1 4 2'],), ['k9 alpha second', 'k2 zeta first', 'k1 4 2']),
])
def test_reorder_logs(args, expected):
    from reorder_logs import reorder_logs

    assert reorder_logs(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([5, 2, 4, 7, 1, 3],), [1, 2, 3, 4, 5, 7]),
    (([2, 1, 2],), [1, 2, 2]),
    (([],), []),
    (([2, 1],), [1, 2]),
    (([4, 3, 2, 1, 0],), [0, 1, 2, 3, 4]),
])
def test_merge_sort(args, expected):
    from merge_sort import merge_sort

    assert merge_sort(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([7, 1, 9, 3], 1), 9),
    (([7, 1, 9, 3], 4), 1),
    (([2, 2, 2], 2), 2),
    (([5], 1), 5),
    (([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4),
    (([3, 2, 1, 5, 6, 4], 2), 5),
    (([9, 8, 7, 6, 5, 4, 3, 2, 1], 3), 7),
    (([9, 8, 7, 6, 5, 4, 3, 2, 1], 8), 2),
])
def test_quickselect(args, expected):
    from quickselect import quickselect

    assert quickselect(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([2, 3, 1, 3, 2, 4, 6, 7, 2, 19], [2, 1, 4, 3]), [2, 2, 2, 1, 4, 3, 3, 6, 7, 19]),
    (([5, 1], []), [1, 5]),
    (([28, 6, 22, 8, 44, 17], [22, 28, 8, 6]), [22, 28, 8, 6, 17, 44]),
])
def test_relative_sort(args, expected):
    from relative_sort import relative_sort

    assert relative_sort(*args) == expected

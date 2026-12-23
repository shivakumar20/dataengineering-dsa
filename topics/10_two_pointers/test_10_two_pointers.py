import pytest


@pytest.mark.parametrize("args, expected", [
    (([2, 7, 11, 15], 9), [1, 2]),
    (([1, 2, 3, 4], 7), [3, 4]),
    (([1, 2], 9), []),
    (([1, 2, 3, 8, 13, 20, 30], 28), [4, 6]),
    (([1, 2, 3, 8, 13, 20, 30], 11), [3, 4]),
    (([-5, -2, 0, 6], -7), [1, 2]),
])
def test_two_sum_sorted(args, expected):
    from two_sum_sorted import two_sum_sorted

    assert two_sum_sorted(*args) == expected


@pytest.mark.parametrize("nums, unique", [
    ([1, 1, 2, 3, 3, 4], [1, 2, 3, 4]),
    ([5, 5, 5], [5]),
    ([-1000, -5, -5, 3, 70, 70, 1000], [-1000, -5, 3, 70, 1000]),
    ([], []),
])
def test_remove_duplicates_sorted(nums, unique):
    from remove_duplicates_sorted import remove_duplicates_sorted

    count = remove_duplicates_sorted(nums)
    assert count == len(unique)
    assert nums[:count] == unique


@pytest.mark.parametrize("args, expected", [
    (([1, 4, 6, 0, 0], 3, [2, 5], 2), [1, 2, 4, 5, 6]),
    (([1], 1, [], 0), [1]),
    (([0], 0, [1], 1), [1]),
    (([4, 5, 0, 0], 2, [1, 2], 2), [1, 2, 4, 5]),
])
def test_merge_in_place(args, expected):
    from merge_in_place import merge_in_place

    merge_in_place(*args)
    assert args[0] == expected


@pytest.mark.parametrize("args, expected", [
    (([-1, 0, 1, 2, -1, -4],), [[-1, -1, 2], [-1, 0, 1]]),
    (([0, 0, 0, 0],), [[0, 0, 0]]),
    (([1, 2],), []),
    (([-1, 2, 5],), []),
    (([-4, -1, -1, 0, 1, 2, 3, 3],), [[-4, 1, 3], [-1, -1, 2], [-1, 0, 1]]),
    (([-3, 0, 1, 2, 3],), [[-3, 0, 3], [-3, 1, 2]]),
    (([-5, 1, 2, 3, 4],), [[-5, 1, 4], [-5, 2, 3]]),
    (([-2, 0, 0, 2, 2],), [[-2, 0, 2]]),
    (([-5, 1, 1, 2, 3, 4],), [[-5, 1, 4], [-5, 2, 3]]),
])
def test_three_sum(args, expected):
    from three_sum import three_sum

    assert sorted(three_sum(*args)) == sorted(expected)


@pytest.mark.parametrize("args, expected", [
    (([1, 8, 6, 2, 5, 4, 8, 3, 7],), 49),
    (([1, 1],), 1),
    (([4, 3, 2, 1, 4],), 16),
    (([0, 2],), 0),
    (([3, 9, 2, 8, 1, 4],), 16),
    (([1, 2, 4, 3],), 4),
    (([5, 1, 1, 5, 1],), 15),
])
def test_max_area(args, expected):
    from max_area import max_area

    assert max_area(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([2, 0, 2, 1, 1, 0],), [0, 0, 1, 1, 2, 2]),
    (([2, 0, 1],), [0, 1, 2]),
    (([],), []),
    (([2, 0, 1, 2, 1, 0, 0, 2, 1, 1],), [0, 0, 0, 1, 1, 1, 1, 2, 2, 2]),
    (([1, 0],), [0, 1]),
])
def test_sort_colors(args, expected):
    from sort_colors import sort_colors

    sort_colors(*args)
    assert args[0] == expected


@pytest.mark.parametrize("args, expected", [
    (([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1],), 6),
    (([4, 2, 0, 3, 2, 5],), 9),
    (([3, 1, 2],), 1),
    (([1, 2, 3],), 0),
    (([],), 0),
    (([3, 0, 2, 0],), 2),
])
def test_trap_rain_water(args, expected):
    from trap_rain_water import trap_rain_water

    assert trap_rain_water(*args) == expected

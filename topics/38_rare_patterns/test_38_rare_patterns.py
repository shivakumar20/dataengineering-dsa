import pytest


@pytest.mark.parametrize("args, expected", [
    (('a large lake', 'lak'), 8),
    (('aaaaab', 'aab'), 3),
    (('abc', 'd'), -1),
    (('abababac', 'ababac'), 2),
    (('ab', 'abc'), -1),
    (('aabaabaaa', 'aabaaa'), 3),
    (('aabaaabaaac', 'aabaaac'), 4),
    (('mississippi', 'issip'), 4),
    (('mississippi', 'issipi'), -1),
])
def test_find_substring(args, expected):
    from find_substring import find_substring

    assert find_substring(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([5, -7, 3, 5], 6), 0),
    (([7, -9, 15, -2], -5), 1),
    (([1, 2, 3], -7), 7),
    (([10, 20, 30, 40], 55), 5),
    (([1, 10, 100], 9), 1),
    (([1, 10, 100], 12), 1),
    (([2, 7, 20], 14), 5),
    (([2, 7, 20], 16), 4),
])
def test_closest_subset_sum(args, expected):
    from closest_subset_sum import closest_subset_sum

    assert closest_subset_sum(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 1, 3, 3], [[0, 2], [2, 4], [3, 4], [0, 4]]), [2, 2, 1, 3]),
    (([7], [[0, 0]]), [1]),
    (([1, 1, 2], []), []),
    (([1, 2, 1, 3, 2, 2, 4], [[4, 6], [0, 0], [1, 4], [0, 6], [3, 3], [2, 5], [5, 6], [0, 3]]), [2, 1, 3, 4, 1, 3, 2, 3]),
])
def test_distinct_in_ranges(args, expected):
    from distinct_in_ranges import distinct_in_ranges

    assert distinct_in_ranges(*args) == expected


def test_range_sum_mutable():
    import random

    from range_sum_mutable import RangeSumMutable

    rng = random.Random(2)
    for size in (1, 8, 23):
        nums = [rng.randint(-9, 9) for _ in range(size)]
        ranges = RangeSumMutable(nums[:])
        assert ranges.total(0, size - 1) == sum(nums)
        for _ in range(200):
            index = rng.randrange(size)
            nums[index] = rng.randint(-9, 9)
            ranges.update(index, nums[index])
            left = rng.randrange(size)
            right = rng.randrange(left, size)
            assert ranges.total(left, right) == sum(nums[left:right + 1])
            assert ranges.total(0, size - 1) == sum(nums)


@pytest.mark.parametrize("args, expected", [
    (([5, 2, 6, 1],), [2, 1, 1, 0]),
    (([-1, -1],), [0, 0]),
    (([3, 2, 1],), [2, 1, 0]),
    (([],), []),
    (([100, -5, 7, 64, -5],), [4, 0, 1, 1, 0]),
])
def test_count_smaller(args, expected):
    from count_smaller import count_smaller

    assert count_smaller(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((4, [[0, 1], [1, 2], [2, 0], [1, 3]]), [[1, 3]]),
    ((2, [[0, 1]]), [[0, 1]]),
    ((3, [[0, 1], [1, 2], [2, 0]]), []),
    ((5, [[0, 1], [1, 2], [2, 3], [3, 1], [3, 4]]), [[0, 1], [3, 4]]),
])
def test_critical_connections(args, expected):
    from critical_connections import critical_connections

    assert sorted(sorted(group) for group in critical_connections(*args)) == expected

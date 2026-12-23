import pytest


@pytest.mark.parametrize("args, expected", [
    (([-1, 0, 3, 5, 9, 12], 9), 4),
    (([-1, 0, 3], 2), -1),
    (([5], 5), 0),
    (([], 1), -1),
    (([1, 3, 5, 7, 9, 11, 13], 1), 0),
    (([1, 3, 5, 7, 9, 11, 13], 3), 1),
    (([1, 3, 5, 7, 9, 11, 13], 5), 2),
    (([1, 3, 5, 7, 9, 11, 13], 7), 3),
    (([1, 3, 5, 7, 9, 11, 13], 9), 4),
    (([1, 3, 5, 7, 9, 11, 13], 11), 5),
    (([1, 3, 5, 7, 9, 11, 13], 13), 6),
    (([1, 3, 5, 7, 9, 11, 13], 6), -1),
    (([1, 3, 5, 7, 9, 11, 13], 14), -1),
])
def test_binary_search(args, expected):
    from binary_search import binary_search

    assert binary_search(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 3, 5, 6], 5), 2),
    (([1, 3, 5, 6], 2), 1),
    (([1, 3, 5, 6], 7), 4),
    (([], 1), 0),
])
def test_search_insert(args, expected):
    from search_insert import search_insert

    assert search_insert(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([5, 7, 7, 8, 8, 10], 8), [3, 4]),
    (([5, 7], 6), [-1, -1]),
    (([2, 2, 2], 2), [0, 2]),
    (([], 1), [-1, -1]),
    (([1, 2, 3], 2), [1, 1]),
    (([1, 2, 2, 2, 2, 2, 3], 2), [1, 5]),
    (([1, 1, 2], 1), [0, 1]),
    (([1, 3, 3], 3), [1, 2]),
    (([1, 3, 5, 7, 9], 9), [4, 4]),
    (([1, 3, 5, 7, 9], 3), [1, 1]),
])
def test_first_and_last(args, expected):
    from first_and_last import first_and_last

    assert first_and_last(*args) == expected


@pytest.mark.parametrize("n, bad", [(5, 4), (1, 1), (10**9, 123_456_789), (10, 10)])
def test_first_bad_version(n, bad):
    from first_bad_version import first_bad_version

    calls = []

    def is_bad(version):
        calls.append(version)
        assert len(calls) <= 64, "too many calls: use binary search"
        return version >= bad

    assert first_bad_version(n, is_bad) == bad


@pytest.mark.parametrize("args, expected", [
    (([4, 5, 6, 7, 0, 1, 2], 0), 4),
    (([4, 5, 6, 7, 0, 1, 2], 3), -1),
    (([3, 1], 1), 1),
    (([1], 1), 0),
    (([6, 7, 8, 1, 2, 3, 4], 6), 0),
    (([6, 7, 8, 1, 2, 3, 4], 7), 1),
    (([6, 7, 8, 1, 2, 3, 4], 8), 2),
    (([6, 7, 8, 1, 2, 3, 4], 1), 3),
    (([6, 7, 8, 1, 2, 3, 4], 2), 4),
    (([6, 7, 8, 1, 2, 3, 4], 3), 5),
    (([6, 7, 8, 1, 2, 3, 4], 4), 6),
    (([6, 7, 8, 1, 2, 3, 4], 5), -1),
    (([6, 7, 8, 1, 2, 3, 4], 9), -1),
    (([6, 7, 8, 1, 2, 3, 4], 0), -1),
    (([3, 4, 5, 6, 1, 2], 3), 0),
    (([3, 4, 5, 6, 1, 2], 4), 1),
    (([3, 4, 5, 6, 1, 2], 5), 2),
    (([3, 4, 5, 6, 1, 2], 6), 3),
    (([3, 4, 5, 6, 1, 2], 1), 4),
    (([3, 4, 5, 6, 1, 2], 2), 5),
])
def test_search_rotated(args, expected):
    from search_rotated import search_rotated

    assert search_rotated(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3), True),
    (([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13), False),
    (([[1]], 1), True),
    (([[1, 3]], 3), True),
    (([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 60), True),
    (([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 10), True),
    (([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 16), True),
    (([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 24), False),
    (([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 0), False),
    (([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 61), False),
    (([[1], [3], [5]], 5), True),
    (([[1], [3], [5]], 2), False),
])
def test_search_matrix(args, expected):
    from search_matrix import search_matrix

    assert search_matrix(*args) == expected


@pytest.mark.parametrize("nums", [[1, 2, 3, 1], [1, 2, 1, 3, 5, 6, 4], [1], [2, 1], [1, 2]])
def test_find_peak(nums):
    from find_peak import find_peak

    i = find_peak(nums)
    padded = [float("-inf"), *nums, float("-inf")]
    assert 0 <= i < len(nums)
    assert padded[i] < padded[i + 1] > padded[i + 2]


@pytest.mark.parametrize("args, expected", [
    (([3, 6, 7, 11], 8), 4),
    (([30, 11, 23, 4, 20], 5), 30),
    (([1], 5), 1),
    (([8, 8], 4), 4),
    (([5, 5, 5], 3), 5),
])
def test_min_eating_speed(args, expected):
    from min_eating_speed import min_eating_speed

    assert min_eating_speed(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 3], 0), 0),
    (([1, 3], 1), 1),
    (([1, 3], 3), 1),
    (([2, 1, 4], 2), 1),
])
def test_weighted_pick(args, expected):
    from weighted_pick import weighted_pick

    assert weighted_pick(*args) == expected

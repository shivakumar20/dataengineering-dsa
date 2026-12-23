import pytest


@pytest.mark.parametrize("args, expected", [
    (([2, 7, 11, 15], 9), [0, 1]),
    (([3, 2, 4], 6), [1, 2]),
    (([3, 3], 6), [0, 1]),
    (([1, 2], 9), []),
])
def test_two_sum(args, expected):
    from two_sum import two_sum

    assert two_sum(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 3, 4, 3], 6), [(2, 4), (3, 3)]),
    (([1, 1, 2, 3], 4), [(1, 3)]),
    (([1, 5, 3, 7, 4, 2], 8), [(1, 7), (3, 5)]),
    (([3], 6), []),
])
def test_pairs_with_sum(args, expected):
    from pairs_with_sum import pairs_with_sum

    assert sorted(pairs_with_sum(*args)) == sorted(expected)


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 3, 1],), True),
    (([1, 2, 3],), False),
    (([],), False),
])
def test_contains_duplicate(args, expected):
    from contains_duplicate import contains_duplicate

    assert contains_duplicate(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('listen', 'silent'), True),
    (('aab', 'abb'), False),
    (('a', 'ab'), False),
    (('', ''), True),
])
def test_is_anagram(args, expected):
    from is_anagram import is_anagram

    assert is_anagram(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((['eat', 'tea', 'tan', 'ate', 'nat', 'bat'],), [['ate', 'eat', 'tea'], ['bat'], ['nat', 'tan']]),
    (([],), []),
    ((['', ''],), [['', '']]),
])
def test_group_anagrams(args, expected):
    from group_anagrams import group_anagrams

    assert sorted(sorted(group) for group in group_anagrams(*args)) == expected


@pytest.mark.parametrize("args, expected", [
    (([100, 4, 200, 1, 3, 2],), 4),
    (([],), 0),
    (([1, 2, 2, 3],), 3),
    (([1, 3, 4, 5],), 3),
    (([0, -1, 1],), 3),
])
def test_longest_consecutive(args, expected):
    from longest_consecutive import longest_consecutive

    assert longest_consecutive(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 1, 1], 2), 2),
    (([1, -1, 0], 0), 3),
    (([3], 3), 1),
    (([1], 0), 0),
])
def test_subarray_sum(args, expected):
    from subarray_sum import subarray_sum

    assert subarray_sum(*args) == expected

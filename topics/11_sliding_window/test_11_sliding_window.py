import pytest


@pytest.mark.parametrize("args, expected", [
    (([2, 1, 5, 1, 3, 2], 3), 9),
    (([-1, -2], 1), -1),
    (([1], 2), None),
    (([1, 2, 3, 4], 2), 7),
    (([4, 2], 2), 6),
    (([9, 1, 1], 1), 9),
])
def test_max_sum_subarray(args, expected):
    from max_sum_subarray import max_sum_subarray

    assert max_sum_subarray(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('abcabcbb',), 3),
    (('bbbb',), 1),
    (('pwwkew',), 3),
    (('',), 0),
    (('abba',), 2),
    (('aab',), 2),
    (('xyxz',), 3),
])
def test_longest_unique_substring(args, expected):
    from longest_unique_substring import longest_unique_substring

    assert longest_unique_substring(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((7, [2, 3, 1, 2, 4, 3]), 2),
    ((100, [1, 2]), 0),
    ((4, [1, 4]), 1),
    ((3, [1, 1, 1, 1, 3]), 1),
    ((6, [1, 2, 3]), 3),
])
def test_min_subarray_len(args, expected):
    from min_subarray_len import min_subarray_len

    assert min_subarray_len(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('AABABBA', 1), 4),
    (('ABAB', 2), 4),
    (('', 1), 0),
    (('ABCDDDE', 1), 4),
    (('AAABB', 0), 3),
    (('BAAAB', 2), 5),
    (('ABBACAAAAC', 1), 6),
    (('ABCDEEFEE', 1), 5),
    (('AABBBBAAAAAB', 2), 7),
])
def test_character_replacement(args, expected):
    from character_replacement import character_replacement

    assert character_replacement(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('cbaebabacd', 'abc'), [0, 6]),
    (('abab', 'ab'), [0, 1, 2]),
    (('a', 'ab'), []),
    (('aaa', 'a'), [0, 1, 2]),
])
def test_find_anagrams(args, expected):
    from find_anagrams import find_anagrams

    assert find_anagrams(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('eceba', 2), 3),
    (('aa', 1), 2),
    (('abc', 0), 0),
    (('aabbcc', 2), 4),
    (('', 3), 0),
])
def test_longest_k_distinct(args, expected):
    from longest_k_distinct import longest_k_distinct

    assert longest_k_distinct(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 1, 2, 3], 2), 7),
    (([1, 2, 1, 3, 4], 3), 3),
    (([1], 2), 0),
    (([5, 5], 1), 3),
])
def test_subarrays_with_k_distinct(args, expected):
    from subarrays_with_k_distinct import subarrays_with_k_distinct

    assert subarrays_with_k_distinct(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('ADOBECODEBANC', 'ABC'), 'BANC'),
    (('a', 'aa'), ''),
    (('aab', 'aab'), 'aab'),
    (('ab', 'b'), 'b'),
    (('bba', 'ab'), 'ba'),
    (('abc', 'cba'), 'abc'),
    (('cabwefgewcwaefgcf', 'cae'), 'cwae'),
    (('xaybzcabc', 'abc'), 'cab'),
    (('aabbbc', 'abc'), 'abbbc'),
])
def test_min_window(args, expected):
    from min_window import min_window

    assert min_window(*args) == expected


def test_hit_counter():
    from hit_counter import HitCounter

    counter = HitCounter()
    for t in (1, 2, 300):
        counter.hit(t)
    assert counter.get_hits(300) == 3
    assert counter.get_hits(301) == 2
    assert counter.get_hits(900) == 0

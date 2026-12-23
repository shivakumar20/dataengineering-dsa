import pytest


@pytest.mark.parametrize("args, expected", [
    (([5, 3, 5, 1, 3],), [5, 3, 1]),
    (([],), []),
    (([1, 1],), [1]),
])
def test_dedupe_keep_order(args, expected):
    from set_dedup import dedupe_keep_order

    assert dedupe_keep_order(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([4, 3, 2, 7, 8, 2, 3, 1],), [2, 3]),
    (([3, 3, 3],), [3]),
    (([1, 2],), []),
])
def test_find_duplicates(args, expected):
    from set_dedup import find_duplicates

    assert find_duplicates(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 2, 3, 4, 4, 5],), [1, 3, 5]),
    (([1, 1],), []),
])
def test_appear_once(args, expected):
    from set_dedup import appear_once

    assert appear_once(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('data engineering data interview',), 3),
    (('',), 0),
])
def test_count_unique_words(args, expected):
    from set_dedup import count_unique_words

    assert count_unique_words(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 2, 3], [2, 3, 4]), [2, 3]),
    (([1], []), []),
    (([64, 3, -7, 3], [3, -7, 64, 9]), [-7, 3, 64]),
])
def test_intersection(args, expected):
    from set_comparison import intersection

    assert intersection(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 1, 2], [2, 3]), [1, 2, 3]),
    (([], []), []),
    (([64, 3], [-7, 3]), [-7, 3, 64]),
])
def test_union(args, expected):
    from set_comparison import union

    assert union(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([5, 6, 5, 7], [6, 8]), [5, 5, 7]),
    (([1], [1]), []),
])
def test_difference(args, expected):
    from set_comparison import difference

    assert difference(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 3], [3, 4, 5]), [1, 2, 4, 5]),
    (([1], [1]), []),
    (([64, 3, 5], [5, -7]), [-7, 3, 64]),
])
def test_symmetric_difference(args, expected):
    from set_comparison import symmetric_difference

    assert symmetric_difference(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2], [1, 2, 3]), True),
    (([1, 5], [1, 2]), False),
    (([], [1]), True),
    (([2, 1], [1, 2]), True),
])
def test_is_subset(args, expected):
    from set_comparison import is_subset

    assert is_subset(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2], [3, 4]), True),
    (([1, 2], [2, 3]), False),
    (([], []), True),
])
def test_are_disjoint(args, expected):
    from set_comparison import are_disjoint

    assert are_disjoint(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 2], [2, 1]), True),
    (([1, 2], [1, 3]), False),
])
def test_same_elements(args, expected):
    from set_comparison import same_elements

    assert same_elements(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[1, 2, 3], [2, 3, 4], [2, 5, 3]],), [2, 3]),
    (([[1], []],), []),
    (([[2, 1, 1]],), [1, 2]),
    (([[64, 3, -7], [3, -7, 64, 1]],), [-7, 3, 64]),
])
def test_common_to_all(args, expected):
    from set_comparison import common_to_all

    assert common_to_all(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[1, 2, 3], [3, 4, 5], [5, 6, 3]],), [3, 5]),
    (([[1, 1], [2]],), []),
])
def test_in_at_least_two(args, expected):
    from set_comparison import in_at_least_two

    assert in_at_least_two(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 4, 6], 6), [3, 5]),
    (([], 3), [1, 2, 3]),
    (([1], 1), []),
    (([1, 2, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20], 20), [3, 9, 16]),
])
def test_missing_numbers(args, expected):
    from set_comparison import missing_numbers

    assert missing_numbers(*args) == expected

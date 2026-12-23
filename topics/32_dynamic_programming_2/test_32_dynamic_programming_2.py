import pytest


@pytest.mark.parametrize("args, expected", [
    ((4, [1, 2, 3], [4, 5, 1]), 3),
    ((5, [10, 40, 30], [2, 3, 4]), 50),
    ((3, [1, 2, 3], [4, 5, 6]), 0),
    ((5, [10, 40, 30, 50], [5, 4, 2, 3]), 80),
    ((0, [5], [1]), 0),
])
def test_knapsack(args, expected):
    from knapsack import knapsack

    assert knapsack(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 5, 11, 5],), True),
    (([1, 2, 3, 5],), False),
    (([2, 2],), True),
    (([3],), False),
    (([1, 2, 5],), False),
])
def test_can_partition(args, expected):
    from can_partition import can_partition

    assert can_partition(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((5, [1, 2, 5]), 4),
    ((3, [2]), 0),
    ((0, [7]), 1),
    ((10, [10]), 1),
    ((6, [1, 2, 3]), 7),
])
def test_coin_combinations(args, expected):
    from coin_combinations import coin_combinations

    assert coin_combinations(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('abcde', 'ace'), 3),
    (('abc', 'def'), 0),
    (('', 'a'), 0),
    (('extract', 'transact'), 5),
    (('aa', 'aaa'), 2),
])
def test_longest_common_subsequence(args, expected):
    from longest_common_subsequence import longest_common_subsequence

    assert longest_common_subsequence(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('horse', 'ros'), 3),
    (('kitten', 'sitting'), 3),
    (('', 'abc'), 3),
    (('same', 'same'), 0),
    (('intention', 'execution'), 5),
    (('abc', 'bc'), 1),
    (('abc', ''), 3),
])
def test_edit_distance(args, expected):
    from edit_distance import edit_distance

    assert edit_distance(*args) == expected


@pytest.mark.parametrize("s, length", [("babad", 3), ("cbbd", 2), ("a", 1), ("abc", 1), ("forgeeksskeegfor", 10), ("aaaa", 4)])
def test_longest_palindrome(s, length):
    from longest_palindrome import longest_palindrome

    result = longest_palindrome(s)
    assert result in s
    assert result == result[::-1]
    assert len(result) == length


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 3, 0, 2],), 3),
    (([1],), 0),
    (([1, 2, 4],), 3),
    (([5, 4, 3],), 0),
    (([2, 1, 4, 5, 2, 9, 7],), 10),
])
def test_max_profit_cooldown(args, expected):
    from max_profit_cooldown import max_profit_cooldown

    assert max_profit_cooldown(*args) == expected

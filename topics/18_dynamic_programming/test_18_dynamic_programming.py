import pytest


@pytest.mark.parametrize("args, expected", [
    ((5,), 8),
    ((1,), 1),
    ((2,), 2),
    ((45,), 1836311903),
])
def test_climb_stairs(args, expected):
    from climb_stairs import climb_stairs

    assert climb_stairs(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([2, 7, 9, 3, 1],), 12),
    (([2, 1, 1, 2],), 4),
    (([],), 0),
    (([5],), 5),
])
def test_rob(args, expected):
    from rob import rob

    assert rob(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([-2, 1, -3, 4, -1, 2, 1, -5, 4],), 6),
    (([-3, -1, -2],), -1),
    (([5],), 5),
])
def test_max_subarray(args, expected):
    from max_subarray import max_subarray

    assert max_subarray(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([2, 3, -2, 4],), 6),
    (([-2, 3, -4],), 24),
    (([-2, 0, -1],), 0),
    (([-2],), -2),
])
def test_max_product(args, expected):
    from max_product import max_product

    assert max_product(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 5, 6, 9], 11), 2),
    (([1, 3, 4], 6), 2),
    (([2], 3), -1),
    (([1], 0), 0),
    (([1], 1), 1),
    (([2, 5], 6), 3),
])
def test_coin_change(args, expected):
    from coin_change import coin_change

    assert coin_change(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('leetcode', ['leet', 'code']), True),
    (('catsandog', ['cats', 'dog', 'sand', 'and', 'cat']), False),
    (('aaaa', ['a', 'aa']), True),
    (('ab', ['a', 'b']), True),
])
def test_word_break(args, expected):
    from word_break import word_break

    assert word_break(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([10, 9, 2, 5, 3, 7, 101, 18],), 4),
    (([7, 7],), 1),
    (([],), 0),
    (([4, 10, 4, 3, 8, 9],), 3),
    (([3, 5, 6, 2, 5, 4, 19, 5, 6, 7, 12],), 6),
    (([2, 5, 7, 3, 8, 9],), 5),
])
def test_length_of_lis(args, expected):
    from length_of_lis import length_of_lis

    assert length_of_lis(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((3, 7), 28),
    ((1, 1), 1),
    ((3, 2), 3),
])
def test_unique_paths(args, expected):
    from unique_paths import unique_paths

    assert unique_paths(*args) == expected

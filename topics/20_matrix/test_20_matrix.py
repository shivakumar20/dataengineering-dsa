import pytest


@pytest.mark.parametrize("args, expected", [
    (([[1, 2, 3], [4, 5, 6]],), [[1, 4], [2, 5], [3, 6]]),
    (([[1]],), [[1]]),
])
def test_transpose(args, expected):
    from transpose import transpose

    assert transpose(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[1, 2], [3, 4]],), [[3, 1], [4, 2]]),
    (([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), [[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
])
def test_rotate_90(args, expected):
    from rotate_90 import rotate_90

    assert rotate_90(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[1, 1, 1], [1, 0, 1], [1, 1, 1]],), [[1, 0, 1], [0, 0, 0], [1, 0, 1]]),
    (([[0, 1], [1, 1]],), [[0, 0], [0, 1]]),
    (([[1, 2]],), [[1, 2]]),
])
def test_set_zeroes(args, expected):
    from set_zeroes import set_zeroes

    set_zeroes(*args)
    assert args[0] == expected


@pytest.mark.parametrize("args, expected", [
    (([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), [1, 2, 3, 6, 9, 8, 7, 4, 5]),
    (([[1, 2, 3]],), [1, 2, 3]),
    (([[1], [2]],), [1, 2]),
    (([],), []),
    (([[1], [2], [3]],), [1, 2, 3]),
    (([[1, 2], [3, 4], [5, 6], [7, 8]],), [1, 2, 4, 6, 8, 7, 5, 3]),
    (([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]],), [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10]),
])
def test_spiral_order(args, expected):
    from spiral_order import spiral_order

    assert spiral_order(*args) == expected

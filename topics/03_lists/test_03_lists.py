import pytest


@pytest.mark.parametrize("args, expected", [
    (([10, 20, 4, 45, 99],), 45),
    (([5, 5, 4],), 4),
    (([5, 5],), None),
    (([-1, -2, -3],), -2),
])
def test_second_largest(args, expected):
    from list_basics import second_largest

    assert second_largest(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 2, 3],), True),
    (([1, 3, 2],), False),
    (([],), True),
    (([2, 1],), False),
    (([1, 2, 1],), False),
])
def test_is_sorted(args, expected):
    from list_basics import is_sorted

    assert is_sorted(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 3, 4],), [2, 4]),
    (([-4, -3],), [-4]),
    (([],), []),
])
def test_only_evens(args, expected):
    from list_basics import only_evens

    assert only_evens(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 3, 2, 4], 2), [1, 3, 4]),
    (([2, 2], 2), []),
    (([1], 9), [1]),
])
def test_remove_value(args, expected):
    from list_basics import remove_value

    assert remove_value(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[1, 2], [3], [4, 5]],), [1, 2, 3, 4, 5]),
    (([[], []],), []),
])
def test_flatten(args, expected):
    from list_basics import flatten

    assert flatten(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, [2, [3, [4]], 5]],), [1, 2, 3, 4, 5]),
    (([],), []),
])
def test_flatten_deep(args, expected):
    from list_basics import flatten_deep

    assert flatten_deep(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 3, 4, 5, 6, 7], 3), [[1, 2, 3], [4, 5, 6], [7]]),
    (([], 2), []),
])
def test_chunk(args, expected):
    from list_basics import chunk

    assert chunk(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 3, 4],), [4, 3, 2, 1]),
    (([5, 10, 15],), [15, 10, 5]),
    (([],), []),
])
def test_reverse_list(args, expected):
    from list_rearranging import reverse_list

    reverse_list(*args)
    assert args[0] == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 3, 4, 5], 2), [4, 5, 1, 2, 3]),
    (([1, 2, 3], 4), [3, 1, 2]),
    (([], 3), []),
    (([1, 2], 0), [1, 2]),
])
def test_rotate_right(args, expected):
    from list_rearranging import rotate_right

    assert rotate_right(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([0, 1, 0, 3, 12],), [1, 3, 12, 0, 0]),
    (([0, 0],), [0, 0]),
    (([1, 2],), [1, 2]),
])
def test_move_zeroes(args, expected):
    from list_rearranging import move_zeroes

    move_zeroes(*args)
    assert args[0] == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 3, 5], [2, 4, 6]), [1, 2, 3, 4, 5, 6]),
    (([1, 2], [2, 3]), [1, 2, 2, 3]),
    (([], [1]), [1]),
])
def test_merge_sorted(args, expected):
    from list_rearranging import merge_sorted

    assert merge_sorted(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 4, 5],), 3),
    (([2, 3, 4, 5],), 1),
    (([3, 1],), 2),
    (([1, 2, 3],), 4),
])
def test_missing_number(args, expected):
    from list_searching import missing_number

    assert missing_number(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([2, 2, 1, 2, 3],), 2),
    (([3, 3, 4, 2, 3, 3],), 3),
    (([5],), 5),
    (([4, 1, 1, 4, 4],), 4),
    (([2, 3, 2, 3, 3],), 3),
    (([5, 6, 5, 6, 5, 5, 6],), 5),
])
def test_majority_element(args, expected):
    from list_searching import majority_element

    assert majority_element(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 3, 4],), [24, 12, 8, 6]),
    (([1, 0, 3],), [0, 3, 0]),
    (([0, 0, 3],), [0, 0, 0]),
    (([5],), [1]),
])
def test_product_except_self(args, expected):
    from list_searching import product_except_self

    assert product_except_self(*args) == expected

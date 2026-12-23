import pytest


@pytest.mark.parametrize("question, expected", [
    ("q1", "O(n)"),
    ("q2", "O(n^2)"),
    ("q3", "O(log n)"),
    ("q4", "O(n^2)"),
    ("q5", "O(n)"),
    ("q6", "O(n log n)"),
    ("q7", "O(n)"),
    ("q8", "O(n^2)"),
    ("q9", "O(2^n)"),
    ("q10", "O(n)"),
    ("q11", "O(1)"),
    ("q12", "O(n log n)"),
    ("q13", "O(n)"),
    ("q14", "O(n^2)"),
])
def test_complexity_quiz(question, expected):
    from complexity_quiz import ANSWERS

    if ANSWERS[question] is None:
        raise NotImplementedError
    assert ANSWERS[question] == expected


def test_add_item():
    from fix_the_bug import add_item

    assert add_item(1) == [1]
    assert add_item(2) == [2]
    mine = []
    assert add_item(3, mine) is mine


def test_make_grid():
    from fix_the_bug import make_grid

    grid = make_grid(2, 3)
    grid[0][0] = 1
    assert grid == [[1, 0, 0], [0, 0, 0]]


def test_drop_evens():
    from fix_the_bug import drop_evens

    assert drop_evens([2, 2, 3, 4, 4, 5]) == [3, 5]


def test_make_multipliers():
    from fix_the_bug import make_multipliers

    assert [f(10) for f in make_multipliers(3)] == [0, 10, 20]


def test_truncating_divide():
    from fix_the_bug import truncating_divide

    assert [truncating_divide(*p) for p in [(7, 2), (-7, 2), (7, -2), (-7, -2)]] == [3, -3, -3, 3]
    assert truncating_divide(-(10**20 + 1), 1) == -(10**20 + 1)


def test_nearly_equal():
    from fix_the_bug import nearly_equal

    assert nearly_equal(0.1 + 0.2, 0.3)
    assert not nearly_equal(0.3, 0.31)


def test_copy_config():
    from fix_the_bug import copy_config

    original = {"db": {"host": "a", "ports": [1]}}
    clone = copy_config(original)
    clone["db"]["ports"].append(2)
    assert original == {"db": {"host": "a", "ports": [1]}}

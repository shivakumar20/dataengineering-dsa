import pytest


@pytest.mark.parametrize("args, expected", [
    ((2, [[1, 0]]), True),
    ((2, [[1, 0], [0, 1]]), False),
    ((3, []), True),
    ((3, [[1, 0], [0, 1]]), False),
    ((4, [[0, 1], [2, 3], [1, 2]]), True),
])
def test_can_finish(args, expected):
    from can_finish import can_finish

    assert can_finish(*args) == expected


@pytest.mark.parametrize("n, prerequisites", [
    (4, [[1, 0], [2, 0], [3, 1], [3, 2]]),
    (3, []),
    (3, [[0, 1], [1, 2]]),
    (2, [[1, 0], [0, 1]]),  # cycle
])
def test_find_order(n, prerequisites):
    from find_order import find_order

    order = find_order(n, prerequisites)
    if prerequisites == [[1, 0], [0, 1]]:
        assert order == []
        return
    assert sorted(order) == list(range(n))
    assert all(order.index(b) < order.index(a) for a, b in prerequisites)


@pytest.mark.parametrize("args, expected", [
    ((3, [[1, 3], [2, 3]]), 2),
    ((3, [[1, 2], [2, 3]]), 3),
    ((2, [[1, 2], [2, 1]]), -1),
    ((2, []), 1),
])
def test_minimum_semesters(args, expected):
    from minimum_semesters import minimum_semesters

    assert minimum_semesters(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((['wrt', 'wrf', 'er', 'ett', 'rftt'],), 'wertf'),
    ((['z', 'x'],), 'zx'),
    ((['z', 'x', 'z'],), ''),
    ((['abc', 'ab'],), ''),
    ((['z', 'z'],), 'z'),
])
def test_alien_order(args, expected):
    from alien_order import alien_order

    assert alien_order(*args) == expected

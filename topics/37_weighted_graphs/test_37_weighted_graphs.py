import pytest


@pytest.mark.parametrize("args, expected", [
    (([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2), 2),
    (([[1, 2, 1]], 2, 1), 1),
    (([[1, 2, 1]], 2, 2), -1),
    (([[1, 2, 1], [2, 3, 2], [1, 3, 4]], 3, 1), 3),
])
def test_network_delay_time(args, expected):
    from network_delay_time import network_delay_time

    assert network_delay_time(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[1, 2, 2], [3, 8, 2], [5, 3, 5]],), 2),
    (([[1, 2, 3], [3, 8, 4], [5, 3, 5]],), 1),
    (([[7]],), 0),
    (([[1, 10], [1, 1]],), 0),
    (([[1, 4, 6]],), 3),
    (([[1], [9]],), 8),
])
def test_minimum_effort_path(args, expected):
    from minimum_effort_path import minimum_effort_path

    assert minimum_effort_path(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1), 700),
    ((3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1), 200),
    ((3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0), 500),
    ((2, [], 0, 1, 3), -1),
])
def test_cheapest_flight(args, expected):
    from cheapest_flight import cheapest_flight

    assert cheapest_flight(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]],), 20),
    (([[3, 12], [-2, 5], [-4, 1]],), 18),
    (([[0, 0]],), 0),
    (([[0, 0], [1, 1], [1, 0]],), 2),
])
def test_min_cost_connect_points(args, expected):
    from min_cost_connect_points import min_cost_connect_points

    assert min_cost_connect_points(*args) == expected

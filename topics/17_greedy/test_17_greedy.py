import pytest


@pytest.mark.parametrize("args, expected", [
    (([7, 1, 5, 3, 6, 4],), 5),
    (([7, 6, 4],), 0),
    (([],), 0),
])
def test_max_profit(args, expected):
    from max_profit import max_profit

    assert max_profit(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([7, 1, 5, 3, 6, 4],), 7),
    (([1, 2, 3],), 2),
    (([3, 2, 1],), 0),
])
def test_max_profit_many(args, expected):
    from max_profit_many import max_profit_many

    assert max_profit_many(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[1, 3], [2, 4], [3, 5]],), 2),
    (([[1, 10], [2, 3], [4, 5]],), 2),
    (([],), 0),
])
def test_max_activities(args, expected):
    from max_activities import max_activities

    assert max_activities(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 3], [1, 1]), 1),
    (([1, 2], [1, 2, 3]), 2),
    (([5], []), 0),
    (([3, 1, 2], [2, 1]), 2),
    (([10, 9, 8, 7], [5, 6, 7, 8]), 2),
])
def test_assign_cookies(args, expected):
    from assign_cookies import assign_cookies

    assert assign_cookies(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([2, 3, 1, 1, 4],), True),
    (([3, 2, 1, 0, 4],), False),
    (([0],), True),
    (([0, 1],), False),
    (([2, 0, 0],), True),
])
def test_can_jump(args, expected):
    from can_jump import can_jump

    assert can_jump(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), 3),
    (([2, 3, 4], [3, 4, 3]), -1),
    (([5], [4]), 0),
    (([2, 4, 0, 0], [1, 1, 1, 3]), 0),
    (([1, 1, 6], [2, 2, 3]), 2),
    (([1, 3], [2, 2]), 1),
])
def test_gas_station(args, expected):
    from gas_station import gas_station

    assert gas_station(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([(4, 20), (1, 10), (1, 40), (1, 30)],), 60),
    (([(2, 100), (1, 19), (2, 27), (1, 25), (3, 15)],), 142),
    (([],), 0),
])
def test_job_sequencing(args, expected):
    from job_sequencing import job_sequencing

    assert job_sequencing(*args) == expected

import pytest


@pytest.mark.parametrize("args, expected", [
    (([[1, 3], [2, 6], [8, 10], [15, 18]],), [[1, 6], [8, 10], [15, 18]]),
    (([[1, 10], [2, 3]],), [[1, 10]]),
    (([[4, 5], [1, 4]],), [[1, 5]]),
    (([],), []),
    (([[1, 3], [5, 8], [6, 10]],), [[1, 3], [5, 10]]),
    (([[1, 9], [2, 3], [4, 5]],), [[1, 9]]),
    (([[1, 2], [5, 10], [6, 7]],), [[1, 2], [5, 10]]),
])
def test_merge_intervals(args, expected):
    from merge_intervals import merge_intervals

    assert merge_intervals(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]), [[1, 2], [3, 10], [12, 16]]),
    (([], [1, 2]), [[1, 2]]),
    (([[3, 4]], [1, 2]), [[1, 2], [3, 4]]),
    (([[1, 3], [6, 9]], [3, 5]), [[1, 5], [6, 9]]),
    (([[1, 3], [6, 9]], [4, 6]), [[1, 3], [4, 9]]),
])
def test_insert_interval(args, expected):
    from insert_interval import insert_interval

    assert insert_interval(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[0, 2], [5, 10], [13, 23], [24, 25]], [[1, 5], [8, 12], [15, 24], [25, 26]]), [[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]]),
    (([[1, 7]], [[3, 10]]), [[3, 7]]),
    (([[1, 3]], []), []),
    (([[1, 10]], [[2, 3], [4, 5], [9, 12]]), [[2, 3], [4, 5], [9, 10]]),
    (([[2, 3], [4, 5], [9, 12]], [[1, 10]]), [[2, 3], [4, 5], [9, 10]]),
])
def test_interval_intersection(args, expected):
    from interval_intersection import interval_intersection

    assert interval_intersection(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[0, 30], [5, 10], [15, 20]],), False),
    (([[5, 10], [0, 5]],), True),
    (([],), True),
    (([[1, 5], [3, 8]],), False),
    (([[10, 20], [1, 2], [15, 16]],), False),
])
def test_can_attend_all(args, expected):
    from can_attend_all import can_attend_all

    assert can_attend_all(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[0, 30], [5, 10], [15, 20]],), 2),
    (([[0, 5], [5, 10]],), 1),
    (([],), 0),
    (([[1, 9], [2, 8], [3, 7]],), 3),
    (([[15, 20], [0, 30], [5, 10]],), 2),
])
def test_min_meeting_rooms(args, expected):
    from min_meeting_rooms import min_meeting_rooms

    assert min_meeting_rooms(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[1, 2], [2, 3], [3, 4], [1, 3]],), 1),
    (([[1, 2], [1, 2], [1, 2]],), 2),
    (([],), 0),
    (([[1, 50], [2, 5], [6, 9]],), 1),
    (([[1, 4], [2, 3], [3, 5], [4, 6]],), 2),
])
def test_erase_overlaps(args, expected):
    from erase_overlaps import erase_overlaps

    assert erase_overlaps(*args) == expected

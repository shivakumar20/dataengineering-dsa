import pytest


@pytest.mark.parametrize("args, expected", [
    (([1, 5, 2, 4, 2],), 2),
    (([1, 2, 3],), -1),
    (([2, 1, -1],), 0),
    (([5],), 0),
    (([],), -1),
])
def test_pivot_index(args, expected):
    from pivot_index import pivot_index

    assert pivot_index(*args) == expected


def test_range_sum():
    from range_sum import RangeSum

    nums = [3, 1, 4, -1, 5, -9]
    ranges = RangeSum(nums)
    for left in range(len(nums)):
        for right in range(left, len(nums)):
            assert ranges.total(left, right) == sum(nums[left:right + 1])


@pytest.mark.parametrize("args, expected", [
    (([0, 1, 1, 0, 1, 1, 1],), 4),
    (([0, 1, 0],), 2),
    (([1, 1],), 0),
    (([],), 0),
    (([0, 0, 1, 0, 0, 0, 1, 1],), 6),
])
def test_longest_balanced(args, expected):
    from longest_balanced import longest_balanced

    assert longest_balanced(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([4, 5, 0, -2, -3, 1], 5), 7),
    (([5], 9), 0),
    (([-1, 2, 9], 2), 2),
    (([3, 3], 3), 3),
])
def test_subarrays_divisible(args, expected):
    from subarrays_divisible import subarrays_divisible

    assert subarrays_divisible(*args) == expected


def test_matrix_sum():
    from matrix_sum import MatrixSum

    assert MatrixSum([[4, -1, 2]]).total(0, 1, 0, 2) == 1

    matrix = [[3, 0, 1, 4], [5, 6, -3, 2], [1, 2, 0, 1]]
    sums = MatrixSum(matrix)
    for row1 in range(3):
        for row2 in range(row1, 3):
            for col1 in range(4):
                for col2 in range(col1, 4):
                    expected = sum(sum(row[col1:col2 + 1]) for row in matrix[row1:row2 + 1])
                    assert sums.total(row1, col1, row2, col2) == expected


@pytest.mark.parametrize("args, expected", [
    (([[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5), [10, 55, 45, 25, 25]),
    (([[1, 1, 5]], 2), [5, 0]),
    (([], 3), [0, 0, 0]),
])
def test_flight_bookings(args, expected):
    from flight_bookings import flight_bookings

    assert flight_bookings(*args) == expected

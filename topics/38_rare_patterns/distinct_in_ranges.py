"""Distinct Values in Ranges (Mo's Algorithm)

Online: https://cses.fi/problemset/task/1734 (Hard)
    There: read the input and count positions from 1.
"""


def distinct_in_ranges(nums, queries):
    """For each query [left, right], both ends included, return how many different values
    nums[left..right] has.

    distinct_in_ranges([1, 2, 1, 3, 3], [[0, 2], [2, 4], [3, 4], [0, 4]])  -> [2, 2, 1, 3]
    distinct_in_ranges([7], [[0, 0]])  -> [1]

    Target: O((n + q) * sqrt n)
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

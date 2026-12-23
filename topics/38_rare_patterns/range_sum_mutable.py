"""Range Sum With Updates (Segment Tree)

Online: https://leetcode.com/problems/range-sum-query-mutable/ (Medium)
"""


class RangeSumMutable:
    """Range sums on a list that changes. Write it as a segment tree.

    update(index, value) replaces one number.
    total(left, right) returns the sum, both ends included.

    Target: O(log n) for both
    """

    def __init__(self, nums):
        raise NotImplementedError

    def update(self, index, value):
        raise NotImplementedError

    def total(self, left, right):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

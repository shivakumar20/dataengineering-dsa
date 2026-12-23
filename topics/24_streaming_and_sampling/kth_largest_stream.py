"""Kth Largest in a Stream

Online: https://leetcode.com/problems/kth-largest-element-in-a-stream/ (Easy)
"""


class KthLargestStream:
    """The k-th largest number of a growing stream, counting duplicates.

    stream = KthLargestStream(2, [4, 8])
    stream.add(5)  -> 5       (4, 5, 8: the 2nd largest is 5)

    `nums` may start with fewer than k numbers, but add() is only called
    when there will be at least k.

    Target: O(log k) per number, O(k) memory
    """

    def __init__(self, k, nums):
        raise NotImplementedError

    def add(self, value):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

"""Moving Average From a Stream

Similar online: https://leetcode.com/problems/k-radius-subarray-averages/ (Medium)
    There: averages of a centred window over a whole list.
Also: https://leetcode.com/problems/moving-average-from-data-stream/ (Easy, LeetCode Premium)
"""


class MovingAverage:
    """Average of the last `size` values of a stream.

    average = MovingAverage(3)
    average.next(1)  -> 1.0
    average.next(5)  -> 3.0       (fewer than 3 values so far: average what you have)

    Target: O(1) per value
    """

    def __init__(self, size):
        raise NotImplementedError

    def next(self, value):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

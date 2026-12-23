"""Time-Based Key-Value Store

Online: https://leetcode.com/problems/time-based-key-value-store/ (Medium)
"""


class TimeMap:
    """A key-value store that remembers history.

    set(key, value, timestamp): timestamps for one key always increase.
    get(key, timestamp): the value that was valid at that time, so the one with the largest
    timestamp <= the given one; "" if there is none.

    You need the same lookup for an "as of" join or a slowly changing dimension.

    Target: O(1) for set, O(log n) for get
    """

    def __init__(self):
        raise NotImplementedError

    def set(self, key, value, timestamp):
        raise NotImplementedError

    def get(self, key, timestamp):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

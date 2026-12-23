"""LRU Cache

Online: https://leetcode.com/problems/lru-cache/ (Medium)
    There: return -1 instead of None.
"""


class LRUCache:
    """A cache holding at most `capacity` items; the least recently used one is evicted.

    get(key) returns the value or None. Both get and put count as use. All O(1).
    """

    def __init__(self, capacity):
        raise NotImplementedError

    def get(self, key):
        raise NotImplementedError

    def put(self, key, value):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

"""Bloom Filter

Similar online: https://leetcode.com/problems/design-hashset/ (Easy)
    There: an exact set, so no false positives.
"""


class BloomFilter:
    """A tiny "have I seen this?" set that never stores the items.

    It holds `bits` bits, all 0. add() switches on `hashes` of them, chosen by hashing the
    item in different ways. might_contain() checks whether they are all on.

    "No" is always right. "Yes" can be wrong: other items may have switched on the same bits.
    Databases use this to skip files that cannot hold a key.

    Target: O(hashes) per call
    """

    def __init__(self, bits, hashes):
        raise NotImplementedError

    def add(self, item):
        raise NotImplementedError

    def might_contain(self, item):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

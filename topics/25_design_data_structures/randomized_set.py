"""Insert, Delete, GetRandom in O(1)

Online: https://leetcode.com/problems/insert-delete-getrandom-o1/ (Medium)
"""


class RandomizedSet:
    """A set that can also return a random member.

    insert(value) returns False if it was already there; remove(value) returns False if it was
    not. get_random() returns any member, each with the same chance.

    Target: O(1) per operation on average
    """

    def __init__(self):
        raise NotImplementedError

    def insert(self, value):
        raise NotImplementedError

    def remove(self, value):
        raise NotImplementedError

    def get_random(self):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

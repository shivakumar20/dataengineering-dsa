"""Build Union-Find

Similar online: https://www.geeksforgeeks.org/problems/disjoint-set-union-find/1 (Medium)
    There: answer a list of union and find queries; y's leader stays the leader.
"""


class UnionFind:
    """Groups of the items 0..n-1. At the start, every item is alone.

    find(x) returns the leader of x's group: the same item for all members.
    union(a, b) joins two groups. It returns False if they were already one group.
    count is the number of groups.

    Target: almost O(1) per call
    """

    def __init__(self, n):
        raise NotImplementedError

    def find(self, x):
        raise NotImplementedError

    def union(self, a, b):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

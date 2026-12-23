"""Downstream Tables (Data Lineage)

Similar online: https://leetcode.com/problems/keys-and-rooms/ (Medium)
    There: check that every room can be reached from room 0.
"""


def downstream_tables(dependencies, table):
    """Each pair (source, target) means that target is built from source. Return a sorted list
    of all tables that need a refresh when `table` changes, directly or indirectly. Leave
    out `table` itself, and survive cycles.

    downstream_tables([('a', 'b'), ('b', 'c'), ('c', 'a')], 'a')  -> ['b', 'c']

    Target: O(V + E)
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

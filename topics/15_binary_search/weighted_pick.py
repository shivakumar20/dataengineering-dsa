"""Random Pick With Weight

Asked at: Meta
Online: https://leetcode.com/problems/random-pick-with-weight/ (Medium)
    There: write a class; pickIndex() rolls the random number itself.
"""


def weighted_pick(weights, roll):
    """Item i has weight weights[i]. Lay the weights end to end on a line; return the index of
    the item covering position `roll` (0 <= roll < sum). With a random roll this is weighted
    sampling.

    weighted_pick([1, 3], 0)  -> 0
    weighted_pick([1, 3], 1)  -> 1

    Target: O(n) to build, O(log n) per pick
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

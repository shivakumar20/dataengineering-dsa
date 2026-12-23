"""Reservoir Sampling

Similar online: https://leetcode.com/problems/linked-list-random-node/ (Medium)
    There: one random value (k = 1) from a linked list.
"""


def reservoir_sample(stream, k, rng):
    """Pick k items fairly from an iterator of unknown length: every item must be equally
    likely. Read it once and never hold more than k items. If there are fewer than k, return
    them all. rng is a random.Random; rng.randrange(n) gives a number from 0 to n - 1.

    reservoir_sample(iter(range(1000)), 3, rng)  -> for example [412, 7, 893]

    Target: O(n) time, O(k) space
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

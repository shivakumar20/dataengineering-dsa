"""Design Hit Counter

Asked at: Google
Similar online: https://leetcode.com/problems/number-of-recent-calls/ (Easy)
    There: count the calls of the last 3000 ms, with one method.
Also: https://leetcode.com/problems/design-hit-counter/ (Medium, LeetCode Premium)
"""


class HitCounter:
    """Count hits during the last 300 seconds. Timestamps never decrease.

    A hit at second t still counts at t + 299 but not at t + 300.
    """

    def __init__(self):
        raise NotImplementedError

    def hit(self, timestamp):
        raise NotImplementedError

    def get_hits(self, timestamp):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

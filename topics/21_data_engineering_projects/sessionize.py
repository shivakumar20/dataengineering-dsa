"""Sessionize Clickstream Events

Similar online: https://leetcode.com/problems/alert-using-same-key-card-three-or-more-times-in-a-one-hour-period/ (Medium)
    There: group by person, sort by time, and find three uses within an hour.
"""


def sessionize(events, gap):
    """Events are (user, timestamp in seconds), in any order. A new session starts when a user
    is quiet for more than `gap` seconds. Return (user, start, end, event_count) tuples
    sorted by user, then start.

    sessionize([('a', 0), ('a', 30)], 30)  -> [('a', 0, 30, 2)]

    Target: O(n log n)
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

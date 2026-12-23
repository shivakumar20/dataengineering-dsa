"""Sliding-Window Rate Limiter

Similar online: https://leetcode.com/problems/design-authentication-manager/ (Medium)
    There: login tokens that expire.
Also similar: https://leetcode.com/problems/logger-rate-limiter/ (Easy, LeetCode Premium)
    There: each message at most once every 10 seconds.
"""


class RateLimiter:
    """Allow at most `limit` requests per user in any `window` seconds.

    allow(user, now) returns True or False. Rejected requests do not count.
    A request at time t stops counting at t + window.
    """

    def __init__(self, limit, window):
        raise NotImplementedError

    def allow(self, user, now):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

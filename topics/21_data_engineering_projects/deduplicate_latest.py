"""Deduplicate Keeping the Latest

Similar online: https://leetcode.com/problems/the-latest-login-in-2020/ (Easy)
    There: find the latest login of each user in 2020, in SQL.
"""


def deduplicate_latest(records):
    """Each record is a dict with 'id' and 'updated_at' (ISO date string). Keep only the newest
    record per id; on equal dates the later one in the list wins. Return them sorted by id.
    (SQL: ROW_NUMBER() OVER (PARTITION BY id ORDER BY updated_at DESC) = 1.)

    See the test file for a full example.

    Target: O(n log n)
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

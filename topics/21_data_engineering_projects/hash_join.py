"""Hash Join

Similar online: https://leetcode.com/problems/combine-two-tables/ (Easy)
    There: write a left join in SQL.
"""


def hash_join(left, right, key):
    """Inner-join two lists of dicts on `key`, like SQL. A key repeated on either side gives
    every combination. Follow left's order, then right's. Shared columns take the right
    value.

    See the test file for a full example.

    Target: O(n + m + output)
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

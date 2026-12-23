"""Accounts Merge (Entity Resolution)

Online: https://leetcode.com/problems/accounts-merge/ (Medium)
"""


def accounts_merge(accounts):
    """Each account is [name, email, email, ...]. Accounts that share an email belong to one
    person; the same name alone proves nothing. Return one [name, sorted emails...] per
    person, in any order.

    accounts_merge([['A', '1@x'], ['A', '2@x'], ['A', '1@x', '2@x']])  -> [['A', '1@x', '2@x']]

    Target: O(total emails * log)
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

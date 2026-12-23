"""Number of Provinces

Online: https://leetcode.com/problems/number-of-provinces/ (Medium)
"""


def count_provinces(connected):
    """connected[i][j] is 1 if city i and city j are directly connected. Cities belong to the
    same province if there is any way between them. Return the number of provinces.

    count_provinces([[1, 1, 0], [1, 1, 0], [0, 0, 1]])  -> 2
    count_provinces([[1, 0, 0], [0, 1, 0], [0, 0, 1]])  -> 3

    Target: O(n^2)
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

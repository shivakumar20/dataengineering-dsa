"""Cheapest Flights Within K Stops

Online: https://leetcode.com/problems/cheapest-flights-within-k-stops/ (Medium)
"""


def cheapest_flight(n, flights, start, end, stops):
    """Cities are 0..n-1 and each flight is [from, to, price]. Return the cheapest price from
    start to end with at most `stops` cities in between, or -1.

    cheapest_flight(4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1)  -> 700
    cheapest_flight(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1)  -> 200

    Target: O(stops * flights)
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

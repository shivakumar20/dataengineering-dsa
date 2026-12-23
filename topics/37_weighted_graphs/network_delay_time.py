"""Network Delay Time

Online: https://leetcode.com/problems/network-delay-time/ (Medium)
"""


def network_delay_time(times, n, start):
    """Nodes are 1..n. Each [a, b, t] means a signal needs t to go from a to b (one way).
    Return how long a signal from start needs to reach every node, or -1 if it cannot.

    network_delay_time([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2)  -> 2
    network_delay_time([[1, 2, 1]], 2, 1)  -> 1

    Target: O(E log V)
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

"""Critical Connections (Bridges)

Online: https://leetcode.com/problems/critical-connections-in-a-network/ (Hard)
"""


def critical_connections(n, connections):
    """Servers 0..n-1 are all connected. Return the connections whose loss would cut some
    server off, in any order.

    critical_connections(4, [[0, 1], [1, 2], [2, 0], [1, 3]])  -> [[1, 3]]
    critical_connections(2, [[0, 1]])  -> [[0, 1]]

    Target: O(V + E)
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

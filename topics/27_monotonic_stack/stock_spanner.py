"""Online Stock Span

Online: https://leetcode.com/problems/online-stock-span/ (Medium)
"""


class StockSpanner:
    """Prices arrive one day at a time.

    next(price) returns for how many days in a row, ending today, the price was
    less than or equal to today's price. Today counts too.

    Prices 5, 3, 4, 6 give 1, 1, 2, 4.

    Target: O(1) per price on average
    """

    def __init__(self):
        raise NotImplementedError

    def next(self, price):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

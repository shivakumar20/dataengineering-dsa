"""Running Mean and Variance"""


class RunningStats:
    """Count, mean and variance of a stream, without storing the numbers.

    add(number)
    mean()       the average; 0.0 when empty
    variance()   the average squared distance from the mean; 0.0 when empty
    merge(other) adds everything `other` has seen to this one, so that partitions can be
                 processed in parallel and then combined, like an aggregation in Spark

    Keep a public `count`. It must stay accurate for large values such as 1e9.

    Target: O(1) time and space for every method
    """

    def __init__(self):
        raise NotImplementedError

    def add(self, number):
        raise NotImplementedError

    def mean(self):
        raise NotImplementedError

    def variance(self):
        raise NotImplementedError

    def merge(self, other):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

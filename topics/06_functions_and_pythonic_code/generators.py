"""Lazy pipelines with yield.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def read_in_batches(items, size):
    """Yield lists of up to `size` items from any iterable, without loading it all."""
    raise NotImplementedError


def running_total(numbers):
    """Yield the cumulative sum after each number.

    Online: https://leetcode.com/problems/running-sum-of-1d-array/ (Easy)
        There: return a list: list(running_total(nums)).
    """
    raise NotImplementedError


def parse_valid_rows(lines):
    """Yield (name, amount) from lines such as "alice, 10.5", skipping bad rows.

    A row is bad if it lacks exactly two fields, has an empty name, or the amount
    is not a number. Strip the spaces. Yield amount as a float.
    """
    raise NotImplementedError

"""Each docstring shows broken code. Say why it fails, then write it correctly.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def add_item(item, bucket=None):
    """Append item to bucket (or to a new list) and return it.

    Broken:
        def add_item(item, bucket=[]):
            bucket.append(item)
            return bucket
    """
    raise NotImplementedError


def make_grid(rows, cols):
    """Return a rows x cols grid of zeros whose rows are independent.

    Broken:
        return [[0] * cols] * rows
    """
    raise NotImplementedError


def drop_evens(nums):
    """Return nums without the even numbers.

    Broken:
        for n in nums:
            if n % 2 == 0:
                nums.remove(n)
        return nums
    """
    raise NotImplementedError


def make_multipliers(n):
    """Return n functions; function i multiplies its argument by i.

    Broken:
        return [lambda x: x * i for i in range(n)]
    """
    raise NotImplementedError


def truncating_divide(a, b):
    """Integer division that rounds towards zero, as in Java or SQL. Exact for huge ints.

    Broken:
        return a // b

    Similar online: https://leetcode.com/problems/divide-two-integers/ (Medium)
        There: the same rounding, but without using *, / or %.
    """
    raise NotImplementedError


def nearly_equal(a, b):
    """Compare two floats safely.

    Broken:
        return a == b      # 0.1 + 0.2 == 0.3 is False
    """
    raise NotImplementedError


def copy_config(config):
    """Return a copy of a nested dict; changing the copy never affects the original.

    Broken:
        return config.copy()
    """
    raise NotImplementedError

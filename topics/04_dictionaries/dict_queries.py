"""Ask questions of a dict.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def is_empty_dict(d):
    """Return True if the dict has no keys.

    is_empty_dict({})  -> True
    is_empty_dict({'a': None})  -> False

    Target: O(1)
    """
    raise NotImplementedError


def common_keys(d1, d2):
    """Return the keys in both dicts, in d1's order.

    common_keys({'x': 1, 'y': 2, 'z': 3}, {'z': 6, 'y': 5})  -> ['y', 'z']
    common_keys({'a': 1}, {})  -> []

    Target: O(n)
    Similar online: https://leetcode.com/problems/minimum-index-sum-of-two-lists/ (Easy)
        There: return the shared strings with the smallest sum of positions.
    """
    raise NotImplementedError


def has_unique_values(d):
    """Return True if no two keys share a value.

    has_unique_values({'a': 1, 'b': 2})  -> True
    has_unique_values({'a': 1, 'b': 1})  -> False

    Target: O(n)
    Similar online: https://leetcode.com/problems/unique-number-of-occurrences/ (Easy)
        There: count the items first, then check that no two counts are equal.
    """
    raise NotImplementedError


def key_of_max(d):
    """Return the key with the largest value (first one on a tie), or None if empty.

    key_of_max({'a': 10, 'b': 25, 'c': 15})  -> 'b'
    key_of_max({'x': 7, 'y': 3, 'z': 7})  -> 'x'

    Target: O(n)
    Similar online: https://leetcode.com/problems/most-frequent-even-element/ (Easy)
        There: find the most frequent even number.
    """
    raise NotImplementedError

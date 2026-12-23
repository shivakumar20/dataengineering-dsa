"""Build and transform.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def dict_from_lists(keys, values):
    """Pair two lists into a dict. Extra items in the longer list are ignored.

    dict_from_lists(['a', 'b'], [1, 2])  -> {'a': 1, 'b': 2}
    dict_from_lists(['a', 'b', 'c'], [1])  -> {'a': 1}

    Target: O(n)
    Online: https://www.geeksforgeeks.org/problems/intro-to-dictionary-python/1 (Easy)
    """
    raise NotImplementedError


def invert_dict(d):
    """Swap keys and values. If a value repeats, the last key wins.

    invert_dict({'a': 1, 'b': 2})  -> {1: 'a', 2: 'b'}
    invert_dict({'a': 1, 'b': 1})  -> {1: 'b'}

    Target: O(n)
    """
    raise NotImplementedError


def invert_dict_grouped(d):
    """Swap keys and values without losing data: value -> list of keys.

    invert_dict_grouped({'a': 1, 'b': 1, 'c': 2})  -> {1: ['a', 'b'], 2: ['c']}
    invert_dict_grouped({})  -> {}

    Target: O(n)
    Similar online: https://leetcode.com/problems/group-the-people-given-the-group-size-they-belong-to/ (Medium)
        There: people who know the size of their group; return the groups.
    """
    raise NotImplementedError


def merge_sum(d1, d2):
    """Merge two dicts, adding the values of shared keys. Do not modify the inputs.

    merge_sum({'a': 2, 'b': 3}, {'a': 1, 'c': 4})  -> {'a': 3, 'b': 3, 'c': 4}
    merge_sum({}, {'x': 1})  -> {'x': 1}

    Target: O(n + m)
    Similar online: https://leetcode.com/problems/merge-similar-items/ (Easy)
        There: lists of [value, weight] instead of dicts; return them sorted by value.
    """
    raise NotImplementedError


def sort_by_value(d):
    """Return the (key, value) pairs as a list, ascending by value. Ties keep their order.

    sort_by_value({'a': 3, 'b': 1, 'c': 2})  -> [('b', 1), ('c', 2), ('a', 3)]
    sort_by_value({})  -> []

    Target: O(n log n)
    Similar online: https://leetcode.com/problems/sort-the-people/ (Easy)
        There: names and heights come as two lists; return the names, tallest first.
    """
    raise NotImplementedError


def without_key(d, key):
    """Return a copy without `key`. A missing key is not an error.

    without_key({'a': 1, 'b': 2}, 'a')  -> {'b': 2}
    without_key({'x': 1}, 'z')  -> {'x': 1}

    Target: O(n)
    """
    raise NotImplementedError

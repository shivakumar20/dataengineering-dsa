"""Scan and filter.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def second_largest(nums):
    """Return the second largest distinct value, or None if there is none. One pass, no
    sorting.

    second_largest([10, 20, 4, 45, 99])  -> 45
    second_largest([5, 5, 4])  -> 4

    Target: O(n)
    Online: https://www.geeksforgeeks.org/problems/second-largest3735/1 (Easy)
        There: return -1 instead of None.
    """
    raise NotImplementedError


def is_sorted(nums):
    """Return True if the list is in non-decreasing order.

    is_sorted([1, 2, 2, 3])  -> True
    is_sorted([1, 3, 2])  -> False

    Target: O(n)
    Online: https://www.geeksforgeeks.org/problems/check-if-an-array-is-sorted0701/1 (Easy)
    """
    raise NotImplementedError


def only_evens(nums):
    """Return the even numbers in order.

    only_evens([1, 2, 3, 4])  -> [2, 4]
    only_evens([-4, -3])  -> [-4]

    Target: O(n)
    Similar online: https://www.geeksforgeeks.org/problems/count-odd-even/1 (Basic)
        There: count the odd and the even numbers instead.
    """
    raise NotImplementedError


def remove_value(nums, value):
    """Return a new list without any occurrence of value.

    remove_value([1, 2, 3, 2, 4], 2)  -> [1, 3, 4]
    remove_value([2, 2], 2)  -> []

    Target: O(n)
    Online: https://leetcode.com/problems/remove-element/ (Easy)
        There: change the list in place and return how many numbers are left.
    """
    raise NotImplementedError


def flatten(nested):
    """Flatten one level of nesting.

    flatten([[1, 2], [3], [4, 5]])  -> [1, 2, 3, 4, 5]
    flatten([[], []])  -> []

    Target: O(total items)
    Similar online: https://leetcode.com/problems/reshape-the-matrix/ (Easy)
        There: flatten a matrix, then cut it into rows of another length.
    """
    raise NotImplementedError


def flatten_deep(nested):
    """Flatten a list nested to any depth.

    flatten_deep([1, [2, [3, [4]], 5]])  -> [1, 2, 3, 4, 5]
    flatten_deep([])  -> []

    Target: O(total items)
    Similar online: https://leetcode.com/problems/flatten-nested-list-iterator/ (Medium)
        There: an iterator class with next() and hasNext().
    """
    raise NotImplementedError


def chunk(items, size):
    """Split a list into batches of `size`; the last may be shorter. (You will do this for
    every bulk insert.)

    chunk([1, 2, 3, 4, 5, 6, 7], 3)  -> [[1, 2, 3], [4, 5, 6], [7]]
    chunk([], 2)  -> []

    Target: O(n)
    Similar online: https://www.hackerrank.com/challenges/text-wrap/problem (Easy)
        There: cut a string into lines of a given width.
    """
    raise NotImplementedError

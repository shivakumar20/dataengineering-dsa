"""Duplicates.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def dedupe_keep_order(items):
    """Remove duplicates, keeping first occurrences in order.

    dedupe_keep_order([5, 3, 5, 1, 3])  -> [5, 3, 1]
    dedupe_keep_order([])  -> []

    Target: O(n)
    Online: https://www.geeksforgeeks.org/problems/remove-duplicates-from-unsorted-array4141/1 (Easy)
    """
    raise NotImplementedError


def find_duplicates(items):
    """Return a sorted list of the values that occur more than once.

    find_duplicates([4, 3, 2, 7, 8, 2, 3, 1])  -> [2, 3]
    find_duplicates([3, 3, 3])  -> [3]

    Target: O(n)
    Online: https://www.geeksforgeeks.org/problems/find-duplicates-in-an-array/1 (Easy)
    """
    raise NotImplementedError


def appear_once(items):
    """Return the values that occur exactly once, in order.

    appear_once([1, 2, 2, 3, 4, 4, 5])  -> [1, 3, 5]
    appear_once([1, 1])  -> []

    Target: O(n)
    Similar online: https://leetcode.com/problems/sum-of-unique-elements/ (Easy)
        There: return the sum of those values.
    """
    raise NotImplementedError


def count_unique_words(sentence):
    """Return the number of different words. Case-sensitive.

    count_unique_words('data engineering data interview')  -> 3
    count_unique_words('')  -> 0

    Target: O(n)
    Similar online: https://www.hackerrank.com/challenges/py-set-add/problem (Easy)
        There: count the different country names, one per line.
    """
    raise NotImplementedError

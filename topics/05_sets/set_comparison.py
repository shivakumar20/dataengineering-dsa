"""Compare two or more lists.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def intersection(a, b):
    """Return a sorted list of the values in both lists, each once.

    intersection([1, 2, 2, 3], [2, 3, 4])  -> [2, 3]
    intersection([1], [])  -> []

    Target: O(n + m)
    Online: https://leetcode.com/problems/intersection-of-two-arrays/ (Easy)
    """
    raise NotImplementedError


def union(a, b):
    """Return a sorted list of the values in either list, each once.

    union([1, 1, 2], [2, 3])  -> [1, 2, 3]
    union([], [])  -> []

    Target: O(n + m)
    Online: https://www.geeksforgeeks.org/problems/union-of-two-arrays3538/1 (Easy)
    """
    raise NotImplementedError


def difference(a, b):
    """Return the items of a that are not in b, keeping a's order and repeats.

    difference([5, 6, 5, 7], [6, 8])  -> [5, 5, 7]
    difference([1], [1])  -> []

    Target: O(n + m)
    Online: https://www.geeksforgeeks.org/problems/in-first-but-second5423/1 (Easy)
    Also similar: https://leetcode.com/problems/find-the-difference-of-two-arrays/ (Easy)
        There: return both differences, each value once.
    """
    raise NotImplementedError


def symmetric_difference(a, b):
    """Return a sorted list of the values in exactly one of the lists.

    symmetric_difference([1, 2, 3], [3, 4, 5])  -> [1, 2, 4, 5]
    symmetric_difference([1], [1])  -> []

    Target: O(n + m)
    Online: https://www.hackerrank.com/challenges/symmetric-difference/problem (Easy)
        There: read the numbers from input and print one result per line.
    """
    raise NotImplementedError


def is_subset(a, b):
    """Return True if every value of a is in b.

    is_subset([1, 2], [1, 2, 3])  -> True
    is_subset([1, 5], [1, 2])  -> False

    Target: O(n + m)
    Online: https://www.hackerrank.com/challenges/py-check-subset/problem (Easy)
        There: read the sets from input and print True or False.
    """
    raise NotImplementedError


def are_disjoint(a, b):
    """Return True if the lists share nothing.

    are_disjoint([1, 2], [3, 4])  -> True
    are_disjoint([1, 2], [2, 3])  -> False

    Target: O(n + m)
    Online: https://www.geeksforgeeks.org/problems/check-for-disjoint-sets-or-arrays/1 (Easy)
    """
    raise NotImplementedError


def same_elements(a, b):
    """Return True if both lists contain the same distinct values, ignoring order and repeats.

    same_elements([1, 2, 2], [2, 1])  -> True
    same_elements([1, 2], [1, 3])  -> False

    Target: O(n + m)
    Similar online: https://leetcode.com/problems/count-pairs-of-similar-strings/ (Easy)
        There: count the pairs of words that use exactly the same letters.
    """
    raise NotImplementedError


def common_to_all(lists):
    """Return a sorted list of the values present in every list.

    common_to_all([[1, 2, 3], [2, 3, 4], [2, 5, 3]])  -> [2, 3]
    common_to_all([[1], []])  -> []

    Target: O(total items)
    Online: https://leetcode.com/problems/intersection-of-multiple-arrays/ (Easy)
    """
    raise NotImplementedError


def in_at_least_two(lists):
    """Return a sorted list of the values that occur in two or more of the lists. Repeats
    inside one list count once.

    in_at_least_two([[1, 2, 3], [3, 4, 5], [5, 6, 3]])  -> [3, 5]
    in_at_least_two([[1, 1], [2]])  -> []

    Target: O(total items)
    Online: https://leetcode.com/problems/two-out-of-three/ (Easy)
        There: there are always three lists, given as three arguments.
    """
    raise NotImplementedError


def missing_numbers(nums, n):
    """Return the numbers from 1..n that are not in nums, ascending.

    missing_numbers([1, 2, 4, 6], 6)  -> [3, 5]
    missing_numbers([], 3)  -> [1, 2, 3]

    Target: O(n)
    Online: https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/ (Easy)
        There: n is the length of the list.
    """
    raise NotImplementedError

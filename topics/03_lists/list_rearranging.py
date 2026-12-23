"""Move things around.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def reverse_list(nums):
    """Reverse the list in place with two pointers. No reverse(), reversed() or slicing.

    nums = [1, 2, 3, 4]  -> becomes [4, 3, 2, 1]
    nums = [5, 10, 15]  -> becomes [15, 10, 5]

    Target: O(n) time, O(1) space
    Online: https://leetcode.com/problems/reverse-string/ (Easy)
        There: the list holds single characters.
    """
    raise NotImplementedError


def rotate_right(nums, k):
    """Return the list rotated right by k. k may exceed the length.

    rotate_right([1, 2, 3, 4, 5], 2)  -> [4, 5, 1, 2, 3]
    rotate_right([1, 2, 3], 4)  -> [3, 1, 2]

    Target: O(n)
    Online: https://leetcode.com/problems/rotate-array/ (Medium)
        There: change the list in place and return nothing.
    """
    raise NotImplementedError


def move_zeroes(nums):
    """Move all zeros to the end in place, keeping the order of the rest.

    nums = [0, 1, 0, 3, 12]  -> becomes [1, 3, 12, 0, 0]
    nums = [0, 0]  -> becomes [0, 0]

    Target: O(n) time, O(1) space
    Asked at: Meta
    Online: https://leetcode.com/problems/move-zeroes/ (Easy)
    """
    raise NotImplementedError


def merge_sorted(a, b):
    """Merge two sorted lists into one sorted list without calling sort.

    merge_sorted([1, 3, 5], [2, 4, 6])  -> [1, 2, 3, 4, 5, 6]
    merge_sorted([1, 2], [2, 3])  -> [1, 2, 2, 3]

    Target: O(n + m)
    Asked at: Microsoft (as linked lists)
    Similar online: https://leetcode.com/problems/merge-two-2d-arrays-by-summing-values/ (Easy)
        There: the items are [id, value]; add the values when an id is in both lists.
    """
    raise NotImplementedError

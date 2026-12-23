"""Comparing strings.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def is_palindrome(s):
    """Return True if s reads the same both ways, ignoring case and everything that is not a
    letter or digit. Aim for two pointers and O(1) extra space.

    is_palindrome('A man, a plan, a canal: Panama')  -> True
    is_palindrome('python')  -> False

    Target: O(n) time, O(1) space
    Asked at: Meta
    Online: https://leetcode.com/problems/valid-palindrome/ (Easy)
    """
    raise NotImplementedError


def common_characters(a, b):
    """Return the set of characters that occur in both strings.

    common_characters('apple', 'pear')  -> {'p', 'a', 'e'}
    common_characters('abc', 'xyz')  -> set()

    Target: O(n + m)
    Similar online: https://leetcode.com/problems/find-common-characters/ (Easy)
        There: any number of words, and repeated letters count.
    """
    raise NotImplementedError


def is_rotation(a, b):
    """Return True if b is a rotated: 'abcd' -> 'cdab'.

    is_rotation('abcd', 'cdab')  -> True
    is_rotation('abcd', 'abdc')  -> False

    Target: O(n)
    Online: https://leetcode.com/problems/rotate-string/ (Easy)
    """
    raise NotImplementedError

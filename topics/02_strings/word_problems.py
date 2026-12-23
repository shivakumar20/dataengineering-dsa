"""Sentences and words.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def count_words(s):
    """Count the words. Extra spaces do not create words.

    count_words('  hello   world  ')  -> 2
    count_words('   ')  -> 0

    Target: O(n)
    Online: https://leetcode.com/problems/number-of-segments-in-a-string/ (Easy)
    """
    raise NotImplementedError


def longest_word_length(s):
    """Return the length of the longest word, or 0 if there are none.

    longest_word_length('python coding interview')  -> 9
    longest_word_length('')  -> 0

    Target: O(n)
    Similar online: https://www.geeksforgeeks.org/problems/display-longest-name0853/1 (Basic)
        There: the words come as a list; return the longest word itself.
    """
    raise NotImplementedError


def reverse_words(s):
    """Reverse the order of the words, joined by single spaces.

    reverse_words('data engineering interview')  -> 'interview engineering data'
    reverse_words('  a  b ')  -> 'b a'

    Target: O(n)
    Online: https://leetcode.com/problems/reverse-words-in-a-string/ (Medium)
    """
    raise NotImplementedError

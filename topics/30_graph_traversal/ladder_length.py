"""Word Ladder

Online: https://leetcode.com/problems/word-ladder/ (Hard)
"""


def ladder_length(begin, end, words):
    """Change one letter at a time to get from begin to end; every word on the way, and end,
    must be in words. Return the number of words in the shortest chain, both ends included,
    or 0.

    ladder_length('cat', 'dog', ['cot', 'cog', 'dog', 'cut'])  -> 4
    ladder_length('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log', 'cog'])  -> 5

    Target: O(number of words * word length^2)
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

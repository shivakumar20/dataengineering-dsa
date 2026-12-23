"""Implement a Trie

Online: https://leetcode.com/problems/implement-trie-prefix-tree/ (Medium)
"""


class Trie:
    """Stores words so that prefix questions are fast.

    insert(word)
    search(word)         True only if exactly this word was inserted
    starts_with(prefix)  True if some inserted word begins with it

    Target: O(length of the word) per call
    """

    def __init__(self):
        raise NotImplementedError

    def insert(self, word):
        raise NotImplementedError

    def search(self, word):
        raise NotImplementedError

    def starts_with(self, prefix):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

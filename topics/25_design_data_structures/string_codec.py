"""Encode and Decode Strings

Online: https://www.geeksforgeeks.org/problems/encode-and-decode-strings/1 (Medium)
Also: https://leetcode.com/problems/encode-and-decode-strings/ (Medium, LeetCode Premium)
"""


class StringCodec:
    """Pack a list of strings into one string, and unpack it again.

    decode(encode(strings)) must give back exactly the same list. The strings may contain any
    character, including whatever separator you choose. Do not use json, pickle or repr.

    Binary file formats solve the same problem when they store text.

    Target: O(total length)
    """

    def encode(self, strings):
        raise NotImplementedError

    def decode(self, text):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

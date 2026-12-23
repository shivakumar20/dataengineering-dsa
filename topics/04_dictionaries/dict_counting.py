"""Count and group.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def count_items(items):
    """Return a dict of item -> number of occurrences.

    count_items([1, 2, 2, 3, 1, 1])  -> {1: 3, 2: 2, 3: 1}
    count_items('aab')  -> {'a': 2, 'b': 1}

    Target: O(n)
    Similar online: https://www.geeksforgeeks.org/problems/frequency-of-array-elements-1587115620/1 (Easy)
        There: the values are 1..n; return a list of counts.
    """
    raise NotImplementedError


def word_frequency(sentence):
    """Return a dict of word -> count. Case-sensitive.

    word_frequency('the cat sat on the mat')  -> {'the': 2, 'cat': 1, 'sat': 1, 'on': 1, 'mat': 1}
    word_frequency('')  -> {}

    Target: O(n)
    Similar online: https://www.hackerrank.com/challenges/word-order/problem (Medium)
        There: read one word per line; print how many different words there are, then their counts.
    """
    raise NotImplementedError


def most_frequent(items):
    """Return the most frequent item. On a tie, the one that appears first. None if empty.

    most_frequent([1, 3, 2, 3, 4, 3])  -> 3
    most_frequent([2, 1, 1, 2])  -> 2

    Target: O(n)
    Online: https://www.geeksforgeeks.org/problems/maximum-occuring-character-1587115620/1 (Easy)
        There: on a tie, return the letter that comes first in the alphabet.
    """
    raise NotImplementedError


def first_unique_char(s):
    """Return the first character that occurs exactly once, or None.

    first_unique_char('aabbcdeff')  -> 'c'
    first_unique_char('aabb')  -> None

    Target: O(n)
    Online: https://leetcode.com/problems/first-unique-character-in-a-string/ (Easy)
        There: return the index, or -1.
    """
    raise NotImplementedError


def group_by_length(words):
    """Return a dict of word length -> list of words, in order.

    group_by_length(['data', 'ai', 'python', 'ml'])  -> {4: ['data'], 2: ['ai', 'ml'], 6: ['python']}
    group_by_length([])  -> {}

    Target: O(n)
    Similar online: https://leetcode.com/problems/rearrange-words-in-a-sentence/ (Medium)
        There: put the words of a sentence in order of their length.
    """
    raise NotImplementedError

"""Transform and count.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def reverse_string(s):
    """Return s reversed.

    reverse_string('python')  -> 'nohtyp'
    reverse_string('')  -> ''

    Target: O(n)
    Online: https://www.geeksforgeeks.org/problems/reverse-a-string/1 (Basic)
    """
    raise NotImplementedError


def count_vowels(s):
    """Count a, e, i, o, u in either case.

    count_vowels('interview')  -> 4
    count_vowels('gym')  -> 0

    Target: O(n)
    Similar online: https://leetcode.com/problems/determine-if-string-halves-are-alike/ (Easy)
        There: count the vowels in both halves of a word and compare.
    """
    raise NotImplementedError


def count_consonants(s):
    """Count letters that are not vowels. Digits, spaces and symbols do not count.

    count_consonants('python')  -> 5
    count_consonants('interview')  -> 5

    Target: O(n)
    Similar online: https://www.geeksforgeeks.org/problems/consonants-and-vowels-check-java/1 (Easy)
        There: compare the two counts: return 1, 0 or -1.
    """
    raise NotImplementedError


def mask_vowels(s):
    """Replace each vowel (either case) with '*'.

    mask_vowels('interview')  -> '*nt*rv**w'
    mask_vowels('GYM')  -> 'GYM'

    Target: O(n)
    Similar online: https://www.geeksforgeeks.org/problems/remove-vowels-from-string1446/1 (Basic)
        There: delete the vowels instead of masking them.
    """
    raise NotImplementedError


def remove_spaces(s):
    """Remove every whitespace character, including tabs and newlines.

    remove_spaces('data engineer')  -> 'dataengineer'
    remove_spaces('a  b\\tc\\n')  -> 'abc'

    Target: O(n)
    Online: https://www.geeksforgeeks.org/problems/remove-spaces0128/1 (Basic)
    """
    raise NotImplementedError


def keep_alphanumeric(s):
    """Keep only letters and digits.

    keep_alphanumeric('data@123#engineer!')  -> 'data123engineer'
    keep_alphanumeric('@#$')  -> ''

    Target: O(n)
    Similar online: https://www.geeksforgeeks.org/problems/remove-all-characters-other-than-alphabets4923/1 (Basic)
        There: remove the digits too.
    """
    raise NotImplementedError


def title_case(s):
    """Capitalise the first letter of each space-separated word and lowercase the rest. Do not
    use str.title().

    title_case('data engineering')  -> 'Data Engineering'
    title_case('HELLO world')  -> 'Hello World'

    Target: O(n)
    Similar online: https://leetcode.com/problems/capitalize-the-title/ (Easy)
        There: words of one or two letters stay lower case.
    """
    raise NotImplementedError


def remove_duplicate_chars(s):
    """Keep only the first occurrence of each character, in order.

    remove_duplicate_chars('programming')  -> 'progamin'
    remove_duplicate_chars('aaaa')  -> 'a'

    Target: O(n)
    Online: https://www.geeksforgeeks.org/problems/remove-all-duplicates-from-a-given-string4321/1 (Easy)
    """
    raise NotImplementedError


def run_length_encode(s):
    """Compress runs of equal characters: 'aaabbc' becomes 'a3b2c1'.

    run_length_encode('aaabbc')  -> 'a3b2c1'
    run_length_encode('abc')  -> 'a1b1c1'

    Target: O(n)
    Online: https://www.geeksforgeeks.org/problems/run-length-encoding/1 (Easy)
    Also similar: https://leetcode.com/problems/string-compression/ (Medium)
        There: work in place, and leave out counts of 1.
    """
    raise NotImplementedError

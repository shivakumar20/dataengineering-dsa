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
    
    x = list(s)
    x = x[::-1]
    x = ''.join(x)
    
    
    return x


def count_vowels(s):
    """Count a, e, i, o, u in either case.

    count_vowels('interview')  -> 4
    count_vowels('gym')  -> 0

    Target: O(n)
    Similar online: https://leetcode.com/problems/determine-if-string-halves-are-alike/ (Easy)
        There: count the vowels in both halves of a word and compare.
    """
    count = 0
    for i in s:
        if i in 'aeiouAEIOU':
            count = count + 1
    
    return count


def count_consonants(s):
    """Count letters that are not vowels. Digits, spaces and symbols do not count.

    count_consonants('python')  -> 5
    count_consonants('interview')  -> 5

    Target: O(n)
    Similar online: https://www.geeksforgeeks.org/problems/consonants-and-vowels-check-java/1 (Easy)
        There: compare the two counts: return 1, 0 or -1.
    """
    count = 0
    for i in s:
        if i.isalpha() and i not in 'aeiouAEIOU':
            count = count + 1
    
    return count


def mask_vowels(s):
    """Replace each vowel (either case) with '*'.

    mask_vowels('interview')  -> '*nt*rv**w'
    mask_vowels('GYM')  -> 'GYM'

    Target: O(n)
    Similar online: https://www.geeksforgeeks.org/problems/remove-vowels-from-string1446/1 (Basic)
        There: delete the vowels instead of masking them.
    """
    
    x = list(s)
    
    y = []
    
    for i in x:
        if i.isalpha():
            
            if i in 'aeiouAEIOU':
                y.append('*')
                
            else:
                y.append(i)
        
        else:
            y.append(i)
    
    y = ''.join(y)
        
    return y


def remove_spaces(s):
    """Remove every whitespace character, including tabs and newlines.

    remove_spaces('data engineer')  -> 'dataengineer'
    remove_spaces('a  b\\tc\\n')  -> 'abc'

    Target: O(n)
    Online: https://www.geeksforgeeks.org/problems/remove-spaces0128/1 (Basic)
    """
    y = []

    for i in s:
        if not i.isspace():
            y.append(i)

    return ''.join(y)


def keep_alphanumeric(s):
    """Keep only letters and digits.

    keep_alphanumeric('data@123# engineer!')  -> 'data123engineer'
    keep_alphanumeric('@#$')  -> ''

    Target: O(n)
    Similar online: https://www.geeksforgeeks.org/problems/remove-all-characters-other-than-alphabets4923/1 (Basic)
        There: remove the digits too.
    """
    y = []

    for i in s:
        
        if i.isalnum():
            y.append(i)
        
    return ''.join(y)


def title_case(s):
    """Capitalise the first letter of each space-separated word and lowercase the rest. Do not
    use str.title().

    title_case('data engineering')  -> 'Data Engineering'
    title_case('HELLO world')  -> 'Hello World'

    Target: O(n)
    Similar online: https://leetcode.com/problems/capitalize-the-title/ (Easy)
        There: words of one or two letters stay lower case.
    """
    x = list(s)

    i = 0

    while i < len(x):
        j = i

        # First character of the word
        x[j] = x[j].upper()

        i += 1

        # Traverse the remaining characters
        while i < len(x):

            if x[i] == " ":
                i += 1
                break

            else:
                x[i] = x[i].lower()
                i += 1

    return "".join(x)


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

"""Working digit by digit.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def count_digits(n):
    """Return how many digits an integer has. Ignore the sign; 0 has one digit.

    count_digits(98765)  -> 5
    count_digits(-42)  -> 2

    Target: O(digits)
    Online: https://www.geeksforgeeks.org/problems/count-total-digits-in-a-number/1 (Easy)
    """
    if n < 0:
        x = n * -1
    else:  
        x = n
    count = 0
    while x != 0:
        count = count + 1
        x = x // 10

    if count == 0:
        return 1

    return count


def sum_of_digits(n):
    """Return the sum of the digits, ignoring the sign.

    sum_of_digits(1234)  -> 10
    sum_of_digits(-567)  -> 18

    Target: O(digits)
    Online: https://www.geeksforgeeks.org/problems/sum-of-digits1742/1 (Easy)
    """
    x = abs(n)
    total = 0
    while x != 0:
        total  = total + (x % 10)
        x = x // 10

    return total


def reverse_integer(n):
    """Reverse the digits using arithmetic only (no strings). Keep the sign; leading zeros
    vanish.

    reverse_integer(1234)  -> 4321
    reverse_integer(-560)  -> -65

    Target: O(digits)
    Online: https://leetcode.com/problems/reverse-integer/ (Medium)
        There: return 0 if the result does not fit in 32 bits.
    """
    total = 0

    x = abs(n)

    if x == 0:
        return 0

    while x != 0:
        total = (total * 10) + (x % 10)
        x = x // 10
    
    total = int(total)

    if n > 0:
        return total
    else:
        return -total


def is_palindrome_number(n):
    """Return True if the integer reads the same both ways. Negatives never do.

    is_palindrome_number(121)  -> True
    is_palindrome_number(-121)  -> False

    Target: O(digits)
    Online: https://leetcode.com/problems/palindrome-number/ (Easy)
    """
    if n < 0:
        return False

    text = str(n)
    reversed_text = text[::-1]

    return text == reversed_text


def count_digit(n, digit):
    """Count how often `digit` occurs in n, ignoring the sign.

    count_digit(122333, 3)  -> 3
    count_digit(1000, 0)  -> 3

    Target: O(digits)
    Similar online: https://leetcode.com/problems/count-digit-appearances/ (Medium)
        There: count the digit in a whole list of numbers.
    """
    x = abs(n)
    
    count = 0
    
    while x > 0:
        
        if (x%10) == digit:
            count = count + 1
        
        x = x//10

    if n == 0 and digit == 0:
        count = 1
    return count

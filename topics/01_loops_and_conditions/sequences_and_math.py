"""Building sequences, simple maths.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def fizz_buzz(n):
    """Return a list of strings for 1..n: 'Fizz' for multiples of 3, 'Buzz' for 5, 'FizzBuzz'
    for both, else the number itself. Empty list when n < 1.

    fizz_buzz(5)  -> ['1', '2', 'Fizz', '4', 'Buzz']

    Target: O(n)
    Online: https://leetcode.com/problems/fizz-buzz/ (Easy)
    """
    raise NotImplementedError


def even_numbers(n):
    """Return all even numbers from 1 to n inclusive.

    even_numbers(10)  -> [2, 4, 6, 8, 10]
    even_numbers(7)  -> [2, 4, 6]

    Target: O(n)
    Similar online: https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/ (Easy)
        There: count the odd numbers between low and high, in O(1).
    """
    raise NotImplementedError


def fibonacci(n):
    """Return a list with the first n Fibonacci numbers, starting 0, 1.

    fibonacci(5)  -> [0, 1, 1, 2, 3]
    fibonacci(1)  -> [0]

    Target: O(n)
    Online: https://www.geeksforgeeks.org/problems/print-first-n-fibonacci-numbers1002/1 (Basic)
    Also similar: https://leetcode.com/problems/fibonacci-number/ (Easy)
        There: return only the n-th number.
    """
    raise NotImplementedError


def sum_of_naturals(n):
    """Return 1 + 2 + ... + n; 0 when n < 1. Write the loop, then the O(1) formula.

    sum_of_naturals(5)  -> 15
    sum_of_naturals(10)  -> 55

    Target: O(1)
    Online: https://www.geeksforgeeks.org/problems/reverse-coding2452/1 (Basic)
    """
    raise NotImplementedError


def factorial(n):
    """Return n! using a loop. Raise ValueError when n is negative.

    factorial(5)  -> 120
    factorial(0)  -> 1

    Target: O(n)
    Online: https://www.geeksforgeeks.org/problems/factorial5739/1 (Basic)
    """
    raise NotImplementedError


def trailing_zeros_in_factorial(n):
    """Return how many zeros n! ends with, without computing n!.

    trailing_zeros_in_factorial(10)  -> 2
    trailing_zeros_in_factorial(25)  -> 6

    Target: O(log n)
    Online: https://leetcode.com/problems/factorial-trailing-zeroes/ (Medium)
    """
    raise NotImplementedError


def gcd(a, b):
    """Return the greatest common divisor without math.gcd. The result is never negative.

    gcd(12, 18)  -> 6
    gcd(7, 5)  -> 1

    Target: O(log min(a, b))
    Online: https://www.geeksforgeeks.org/problems/gcd-of-two-numbers3459/1 (Basic)
    """
    raise NotImplementedError


def lcm(a, b):
    """Return the least common multiple (0 if either is 0). Reuse your gcd.

    lcm(4, 6)  -> 12
    lcm(7, 5)  -> 35

    Target: O(log min(a, b))
    Online: https://www.geeksforgeeks.org/problems/lcm-of-two-numbers/1 (Easy)
    """
    raise NotImplementedError

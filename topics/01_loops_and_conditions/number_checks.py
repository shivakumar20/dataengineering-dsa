"""Yes/no questions about numbers.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def is_prime(n):
    """Return True if n is a prime number. Anything below 2 is not prime.

    is_prime(13)  -> True
    is_prime(10)  -> False

    Target: O(sqrt n)
    Online: https://www.geeksforgeeks.org/problems/prime-number2314/1 (Easy)
    """
    
    if n < 2:
        return False
    

    for i in range(2,n):
        
        if n%i == 0:
            return False
    
    return True


def is_leap_year(year):
    """Return True for a leap year: divisible by 4, except century years, which must be
    divisible by 400.

    is_leap_year(2024)  -> True
    is_leap_year(1900)  -> False

    Target: O(1)
    Online: https://www.geeksforgeeks.org/problems/leap-year0943/1 (Basic)
    """
    if (year%4) == 0:
        if(year%100) !=0:
            return True
        else:
            # only century years get here: 1900, 2000, ...
            if (year % 400) == 0:
                return True
            else:
                return False
    else:
        return False


def is_power_of_two(n):
    """Return True if n is 1, 2, 4, 8, ... Try it with a loop, then with one bitwise
    expression.

    is_power_of_two(16)  -> True
    is_power_of_two(18)  -> False

    Target: O(1)
    Online: https://leetcode.com/problems/power-of-two/ (Easy)
    """
    for i in range(0,n):
        if (2 ** i) == n:
            return True
        elif (2 ** i) > n:
            return False
    
    return False


def is_perfect_square(n):
    """Return True if n is the square of a whole number. Stay correct for very large n (floats
    will not).

    is_perfect_square(49)  -> True
    is_perfect_square(14)  -> False

    Target: O(log n)
    Online: https://leetcode.com/problems/valid-perfect-square/ (Easy)
    """
    low = 0
    high = n

    while low <= high:
        mid = (low + high) // 2

        if (mid * mid) == n:
            return True

        elif (mid * mid) < n:
            low = mid + 1

        else:
            high = mid - 1

    
    return False


def is_armstrong(n):
    """Raise every digit of n to the number of digits and add them up. Return True if that
    gives n again (153 = 1+125+27).

    is_armstrong(153)  -> True
    is_armstrong(123)  -> False

    Target: O(digits)
    Online: https://www.geeksforgeeks.org/problems/armstrong-numbers2727/1 (Easy)
    """
    
    if 1 <= n <= 9:
        return True
    
    j = n
    
    num_count = 0
    
    while j > 0:
        j = j//10
        num_count = num_count + 1
    
    ams = 0
    
    num = n
    
    while num > 0:
        
        x = num%10
        
        ams = ams + (x ** num_count)
        
        num = num //10
    
    if ams == n:
        return True
    
    else:
        return False 


def have_opposite_signs(a, b):
    """Return True if one number is positive and the other negative. Zero has no sign.

    have_opposite_signs(-5, 10)  -> True
    have_opposite_signs(-3, -7)  -> False

    Target: O(1)
    Similar online: https://leetcode.com/problems/sign-of-the-product-of-an-array/ (Easy)
        There: find the sign of the product of a whole list.
    """
    if (a*b) < 0:
        
        return True
    
    elif (a*b) == 0:
        return False
    
    return False


def largest_of_three(a, b, c):
    """Return the largest of three numbers without calling max().

    largest_of_three(10, 25, 18)  -> 25
    largest_of_three(7, 7, 3)  -> 7

    Target: O(1)
    Online: https://www.geeksforgeeks.org/problems/greatest-of-three-numbers2520/1 (Basic)
    """
    largest = a

    if b > largest:
        largest = b

    if c > largest:
        largest = c

    return largest

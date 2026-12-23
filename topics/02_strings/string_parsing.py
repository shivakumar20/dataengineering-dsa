"""Parsing: company favourites.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def add_strings(a, b):
    """Add two non-negative integers given as strings. You may not convert a whole string with
    int().

    add_strings('11', '123')  -> '134'
    add_strings('999', '1')  -> '1000'

    Target: O(max(n, m))
    Asked at: Meta
    Online: https://leetcode.com/problems/add-strings/ (Easy)
    """
    raise NotImplementedError


def string_to_integer(s):
    """Parse a leading integer: skip leading spaces, accept one optional + or -, read digits
    until a non-digit. Return 0 if there are none. Clamp to the 32-bit signed range.

    string_to_integer('   -42')  -> -42
    string_to_integer('4193 words')  -> 4193

    Target: O(n)
    Asked at: Microsoft, Goldman Sachs
    Online: https://leetcode.com/problems/string-to-integer-atoi/ (Medium)
    """
    raise NotImplementedError


def roman_to_integer(s):
    """Convert a valid Roman numeral to an integer.

    roman_to_integer('MCMXCIV')  -> 1994
    roman_to_integer('III')  -> 3

    Target: O(n)
    Asked at: Microsoft, Goldman Sachs
    Online: https://leetcode.com/problems/roman-to-integer/ (Easy)
    """
    raise NotImplementedError


def excel_column_number(title):
    """Convert a spreadsheet column title to its number: A=1, Z=26, AA=27.

    excel_column_number('AB')  -> 28
    excel_column_number('A')  -> 1

    Target: O(n)
    Asked at: Microsoft
    Online: https://leetcode.com/problems/excel-sheet-column-number/ (Easy)
    """
    raise NotImplementedError

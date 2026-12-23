"""Files, exceptions, context managers.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def safe_divide(a, b):
    """Return a / b, or None when b is zero. Other errors must still be raised.

    Similar online: https://www.hackerrank.com/challenges/exceptions/problem (Easy)
        There: print the error message instead of returning None.
    """
    raise NotImplementedError


def total_by_category(csv_path):
    """Read a CSV with columns `category` and `amount`; return {category: total}.

    Skip rows whose amount is not a number. Use csv.DictReader.

    Similar online: https://leetcode.com/problems/find-total-time-spent-by-each-employee/ (Easy)
        There: add up the time per employee and day, in SQL.
    """
    raise NotImplementedError


def json_lines_to_dicts(path):
    """Read a JSON Lines file (one object per line).

    Return (records, bad_line_numbers). Line numbers start at 1; ignore blank lines.
    """
    raise NotImplementedError


class Transaction:
    """Context manager around a dict acting as a tiny database.

    If the with-block raises, restore the dict to how it was and let the
    exception through. If not, keep the changes.
    """

    def __init__(self, table):
        raise NotImplementedError

    def __enter__(self):
        raise NotImplementedError

    def __exit__(self, exc_type, exc, tb):
        raise NotImplementedError

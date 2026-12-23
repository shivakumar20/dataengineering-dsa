"""Functions that make functions.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


def make_counter():
    """Return a function that returns 1, 2, 3, ... on successive calls.

    Each counter keeps its own count.
    """
    raise NotImplementedError


def call_logger(log):
    """Decorator factory: append the function's name to `log` on every call.

    The decorated function must keep its result, arguments, name and docstring.

    Similar online: https://www.hackerrank.com/challenges/standardize-mobile-number-using-decorators/problem (Easy)
        There: write a decorator that cleans up phone numbers.
    """
    raise NotImplementedError


def retry(times):
    """Decorator factory: call the function up to `times` times until it succeeds.

    If every attempt raises, let the last exception through.
    """
    raise NotImplementedError


def memoize(func):
    """Decorator: remember results by positional arguments. Do not use functools caches."""
    raise NotImplementedError

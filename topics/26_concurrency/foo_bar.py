"""Print FooBar Alternately

Online: https://leetcode.com/problems/print-foobar-alternately/ (Medium)
"""


class FooBar:
    """Two threads share this object: one calls foo(), the other calls bar().

    Together they must print "foobar" n times: foo, bar, foo, bar, ...
    """

    def __init__(self, n):
        raise NotImplementedError

    def foo(self, print_foo):
        """Call print_foo() n times, each time when it is foo's turn."""
        raise NotImplementedError

    def bar(self, print_bar):
        """Call print_bar() n times, each time right after a foo."""
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

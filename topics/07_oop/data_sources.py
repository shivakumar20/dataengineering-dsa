"""Abstraction and polymorphism.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""

from abc import ABC, abstractmethod


class DataSource(ABC):
    """Base class: subclasses implement read(), which returns a list of dicts.

    Similar online: https://www.hackerrank.com/challenges/30-abstract-classes/problem (Easy)
        There: write a subclass of an abstract Book class.
    """

    @abstractmethod
    def read(self):
        ...

    def count(self):
        """Return how many rows read() gives. Works for every subclass."""
        raise NotImplementedError


class ListSource(DataSource):
    """ListSource(rows): read() returns the rows."""

    def __init__(self, rows):
        raise NotImplementedError

    def read(self):
        raise NotImplementedError


class FilteredSource(DataSource):
    """FilteredSource(source, keep): only rows of another source where keep(row) is true.

    This is composition: it wraps any DataSource, including another FilteredSource.
    """

    def __init__(self, source, keep):
        raise NotImplementedError

    def read(self):
        raise NotImplementedError

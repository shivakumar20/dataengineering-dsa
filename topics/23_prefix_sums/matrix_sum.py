"""Range Sum Query 2D

Online: https://leetcode.com/problems/range-sum-query-2d-immutable/ (Medium)
"""


class MatrixSum:
    """Answer many "sum of this rectangle" questions about one matrix.

    MatrixSum([[1, 2], [3, 4]]).total(0, 1, 1, 1)  -> 6      (column 1 of both rows)

    total(row1, col1, row2, col2): top-left and bottom-right corner, both included.

    Target: O(rows * cols) once in __init__, then O(1) per question
    """

    def __init__(self, matrix):
        raise NotImplementedError

    def total(self, row1, col1, row2, col2):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

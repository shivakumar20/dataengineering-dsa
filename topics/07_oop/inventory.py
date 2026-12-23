"""Container dunder methods.

Work top to bottom. Add a comment with the time and space complexity to each solution.
"""


class Inventory:
    """Item counts that behave like a built-in container.

    inv = Inventory({"pen": 2})
    inv["pen"] -> 2, inv["ink"] -> 0 (missing items count as 0)
    inv["pen"] = 5; setting 0 removes the item; a negative value raises ValueError
    "pen" in inv; len(inv) is the number of different items; iterating gives sorted names
    inv1 + inv2 -> a new Inventory with the counts added

    Similar online: https://www.hackerrank.com/challenges/class-1-dealing-with-complex-numbers/problem (Medium)
        There: write the operators (+, -, *, ...) of a complex number class.
    """

    def __init__(self, items=None):
        raise NotImplementedError

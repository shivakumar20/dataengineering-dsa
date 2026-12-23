"""Circular Queue (Ring Buffer)

Online: https://leetcode.com/problems/design-circular-queue/ (Medium)
"""


class CircularQueue:
    """A queue with a fixed number of places that reuses them in a circle (a ring buffer).

    enqueue(value) returns False when the queue is full, dequeue() returns False when it is
    empty; otherwise they do their work and return True.
    front() and rear() return the oldest and newest value, or -1 when empty.

    Target: O(1) per operation, without moving items
    """

    def __init__(self, size):
        raise NotImplementedError

    def enqueue(self, value):
        raise NotImplementedError

    def dequeue(self):
        raise NotImplementedError

    def front(self):
        raise NotImplementedError

    def rear(self):
        raise NotImplementedError

    def is_empty(self):
        raise NotImplementedError

    def is_full(self):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

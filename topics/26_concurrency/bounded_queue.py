"""Bounded Blocking Queue

Similar online: https://leetcode.com/problems/building-h2o/ (Medium)
    There: let threads through in groups of two H and one O.
Also: https://leetcode.com/problems/design-bounded-blocking-queue/ (Medium, LeetCode Premium)
"""


class BoundedQueue:
    """A queue between producer and consumer threads that holds at most `capacity` items.

    put(item) waits while the queue is full, get() waits while it is empty.
    size() returns the number of items in it now.

    This is "backpressure": a fast producer has to slow down for a slow consumer.
    Build it with threading.Condition or semaphores, not with queue.Queue.
    """

    def __init__(self, capacity):
        raise NotImplementedError

    def put(self, item):
        raise NotImplementedError

    def get(self):
        """Remove and return the oldest item."""
        raise NotImplementedError

    def size(self):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

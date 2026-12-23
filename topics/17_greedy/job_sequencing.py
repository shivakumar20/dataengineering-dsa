"""Job Sequencing

Asked at: Flipkart
Online: https://www.geeksforgeeks.org/problems/job-sequencing-problem-1587115620/1 (Medium)
    There: deadlines and profits come as two lists; return [number of jobs, profit].
"""


def job_sequencing(jobs):
    """Each job is (deadline, profit) and takes one time slot; it must be done in a slot <= its
    deadline. Slots start at 1. Return the best total profit.

    job_sequencing([(4, 20), (1, 10), (1, 40), (1, 30)])  -> 60
    job_sequencing([(2, 100), (1, 19), (2, 27), (1, 25), (3, 15)])  -> 142

    Target: O(n log n + n * max deadline)
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

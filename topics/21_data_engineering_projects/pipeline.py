"""Pipeline Orchestrator

Similar online: https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/ (Medium)
    There: recipes that need other recipes; return those you can cook.
"""


class Pipeline:
    """A tiny DAG orchestrator, like a miniature Airflow.

    pipeline.add_task(name, func, depends_on=()) registers a task. Dependencies may be
    added later than the tasks that need them. A duplicate name raises ValueError.

    pipeline.run() runs every task after its dependencies, calling func(*results) with the
    dependencies' results in the order listed. It returns {name: status}, where status is
      "success"
      "failed"    func raised an exception
      "skipped"   something it depends on, directly or not, failed
    An unknown dependency or a cycle raises ValueError before any task runs.
    """

    def __init__(self):
        raise NotImplementedError

    def add_task(self, name, func, depends_on=()):
        raise NotImplementedError

    def run(self):
        raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

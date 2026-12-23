"""Log Parser and Aggregator

Similar online: https://leetcode.com/problems/subdomain-visit-count/ (Medium)
    There: add up the visits per domain from lines of text.
"""


def summarize_logs(lines):
    """Lines look like '2025-01-01T10:00:00 ERROR payment timeout' (timestamp, level, service,
    message). Return {'by_level': {level: count}, 'errors_by_service': {service: count},
    'malformed': count}. A line is malformed if it has fewer than 4 parts or its level is
    not INFO, WARN or ERROR. `lines` may be a generator: read it once.

    See the test file for a full example.

    Target: O(n) time, O(services) space
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

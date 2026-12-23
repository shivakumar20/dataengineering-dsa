"""Flatten Nested JSON"""


def flatten_json(record):
    """Turn a nested JSON-like object (dicts and lists) into one flat dict. Join the keys with
    dots and use list positions as keys. Keep an empty dict or list as a value.

    flatten_json({'tags': ['a', 'b']})  -> {'tags.0': 'a', 'tags.1': 'b'}

    Target: O(total size)
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

"""Parallel Downloads With a Thread Pool"""


def fetch_all(fetch, keys, workers):
    """Call fetch(key) for every key, with up to `workers` calls running at the same time.
    Return the results in the order of keys. If a call raises, put None in its place and
    carry on.

    fetch_all(download, ["a.csv", "b.csv"], workers=2)  -> [contents of a, contents of b]

    Target: about len(keys) / workers rounds of waiting
    """
    raise NotImplementedError


# --- My notes ---------------------------------------------------------------
# Brute force:
# Better idea:
# Time:            Space:
# Mistake I made:

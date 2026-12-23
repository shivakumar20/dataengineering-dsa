import pytest


@pytest.mark.parametrize("args, expected", [
    (([3, 2, 1, 5, 6, 4], 2), 5),
    (([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4),
    (([5, 5, 5], 2), 5),
    (([1], 1), 1),
])
def test_kth_largest(args, expected):
    from kth_largest import kth_largest

    assert kth_largest(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 1, 1, 2, 2, 3], 2), [1, 2]),
    (([4], 1), [4]),
])
def test_top_k_frequent(args, expected):
    from top_k_frequent import top_k_frequent

    assert sorted(top_k_frequent(*args)) == sorted(expected)


@pytest.mark.parametrize("args, expected", [
    ((['i', 'love', 'sql', 'i', 'love', 'code'], 2), ['i', 'love']),
    ((['b', 'a'], 2), ['a', 'b']),
])
def test_top_k_words(args, expected):
    from top_k_words import top_k_words

    assert top_k_words(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[1, 3], [-2, 2]], 1), [[-2, 2]]),
    (([[3, 3], [5, -1], [-2, 4]], 2), [[-2, 4], [3, 3]]),
    (([[-5, 0], [3, 3], [1, -2]], 2), [[1, -2], [3, 3]]),
])
def test_k_closest(args, expected):
    from k_closest import k_closest

    assert sorted(k_closest(*args)) == sorted(expected)


@pytest.mark.parametrize("args, expected", [
    (([[1, 4, 5], [1, 3, 4], [2, 6]],), [1, 1, 2, 3, 4, 4, 5, 6]),
    (([[], [1]],), [1]),
    (([],), []),
])
def test_merge_k_sorted(args, expected):
    from merge_k_sorted import merge_k_sorted

    assert merge_k_sorted(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((['A', 'A', 'A', 'B', 'B', 'B'], 2), 8),
    ((['A', 'A', 'B'], 0), 3),
    ((['A'], 5), 1),
    ((['A', 'A', 'A'], 1), 5),
    ((['A', 'A', 'A', 'B', 'C', 'C'], 2), 7),
    ((['A', 'A', 'B', 'B', 'C', 'C', 'D'], 1), 7),
])
def test_least_interval(args, expected):
    from least_interval import least_interval

    assert least_interval(*args) == expected


def test_median_finder():
    import random
    import statistics

    from median_finder import MedianFinder

    rng = random.Random(1)
    finder, seen = MedianFinder(), []
    for _ in range(200):
        number = rng.randint(-50, 50)
        finder.add(number)
        seen.append(number)
        assert finder.median() == statistics.median(seen)

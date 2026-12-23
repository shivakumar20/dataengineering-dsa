import pytest


def test_moving_average():
    from moving_average import MovingAverage

    average = MovingAverage(3)
    results = [average.next(value) for value in (1, 5, 3, 10, -4)]
    assert results == pytest.approx([1, 3, 3, 6, 3])


def test_kth_largest_stream():
    import random

    from kth_largest_stream import KthLargestStream

    stream = KthLargestStream(1, [])
    assert [stream.add(n) for n in (-3, -2, -4, 0)] == [-3, -2, -2, 0]

    rng = random.Random(3)
    seen = [rng.randint(-20, 20) for _ in range(10)]
    stream = KthLargestStream(4, seen[:])
    for _ in range(100):
        number = rng.randint(-20, 20)
        seen.append(number)
        assert stream.add(number) == sorted(seen)[-4]


@pytest.mark.parametrize("args, expected", [
    (('aabc',), 'a#bb'),
    (('bb',), 'b#'),
    (('abab',), 'aab#'),
    (('',), ''),
])
def test_first_unique_in_stream(args, expected):
    from first_unique_in_stream import first_unique_in_stream

    assert first_unique_in_stream(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 1, 1, 3, 3, 2, 2, 2],), [1, 2]),
    (([3, 2, 3],), [3]),
    (([1, 2, 3],), []),
    (([1, 2],), [1, 2]),
    (([],), []),
    (([0, 0, 0],), [0]),
    (([1, 1, 2, 3],), [1]),
    (([1, 2, 3, 1, 2, 4, 1, 2],), [1, 2]),
])
def test_heavy_hitters(args, expected):
    from heavy_hitters import heavy_hitters

    assert sorted(heavy_hitters(*args)) == sorted(expected)


def test_reservoir_sample():
    import random
    from collections import Counter

    from reservoir_sample import reservoir_sample

    rng = random.Random(7)
    assert sorted(reservoir_sample(iter("ab"), 5, rng)) == ["a", "b"]

    runs, picked = 4000, Counter()
    for _ in range(runs):
        sample = reservoir_sample(iter(range(8)), 2, rng)
        assert len(set(sample)) == 2
        picked.update(sample)
    for item in range(8):  # a fair sample picks each item in about 25% of the runs
        assert 0.215 < picked[item] / runs < 0.285, f"item {item}: {picked[item] / runs:.1%}"


def test_running_stats():
    import statistics

    from running_stats import RunningStats

    def stats_of(numbers):
        stats = RunningStats()
        for number in numbers:
            stats.add(number)
        return stats

    assert (stats_of([]).mean(), stats_of([]).variance()) == (0, 0)
    numbers = [2.0, 4.0, 4.0, 5.0, 9.0, -3.0, 7.5]
    big = [1e9 + 4, 1e9 + 7, 1e9 + 13, 1e9 + 16]
    for data in ([5.0], numbers, big):
        stats = stats_of(data)
        assert stats.count == len(data)
        assert stats.mean() == pytest.approx(statistics.mean(data))
        assert stats.variance() == pytest.approx(statistics.pvariance(data))

    # merging partitions gives the same answer as one pass
    for cut in range(len(numbers) + 1):
        left, right = stats_of(numbers[:cut]), stats_of(numbers[cut:])
        left.merge(right)
        assert left.count == len(numbers)
        assert left.mean() == pytest.approx(statistics.mean(numbers))
        assert left.variance() == pytest.approx(statistics.pvariance(numbers))


def test_bloom_filter():
    from bloom_filter import BloomFilter

    seen = BloomFilter(bits=4000, hashes=4)
    assert not seen.might_contain("user-1")
    for i in range(400):
        seen.add(f"user-{i}")
    assert all(seen.might_contain(f"user-{i}") for i in range(400))  # never a wrong "no"
    wrong = sum(seen.might_contain(f"other-{i}") for i in range(2000))
    assert wrong < 100  # in theory about 24; many more means your hashes are not independent

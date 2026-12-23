import pytest


def test_summarize_logs():
    from summarize_logs import summarize_logs

    lines = [
        "2025-01-01T10:00:00 ERROR payment card timeout",
        "2025-01-01T10:00:01 INFO auth login ok",
        "broken line",
        "2025-01-01T10:00:02 ERROR payment retry failed",
        "2025-01-01T10:00:03 LOUD auth what is this",
        "2025-01-01T10:00:04 INFO auth",
        "",
    ]
    assert summarize_logs(line for line in lines) == {
        "by_level": {"ERROR": 2, "INFO": 1},
        "errors_by_service": {"payment": 2},
        "malformed": 4,
    }


@pytest.mark.parametrize("args, expected", [
    (([{'id': 2, 'updated_at': '2025-01-01', 'v': 'a'}, {'id': 1, 'updated_at': '2025-01-05', 'v': 'b'}, {'id': 2, 'updated_at': '2025-01-03', 'v': 'c'}, {'id': 2, 'updated_at': '2025-01-02', 'v': 'd'}, {'id': 1, 'updated_at': '2025-01-05', 'v': 'e'}],), [{'id': 1, 'updated_at': '2025-01-05', 'v': 'e'}, {'id': 2, 'updated_at': '2025-01-03', 'v': 'c'}]),
    (([],), []),
])
def test_deduplicate_latest(args, expected):
    from deduplicate_latest import deduplicate_latest

    assert deduplicate_latest(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([{'id': 1, 'a': 'x'}, {'id': 2, 'a': 'y'}], [{'id': 1, 'b': 10}, {'id': 1, 'b': 20}, {'id': 3, 'b': 30}], 'id'), [{'id': 1, 'a': 'x', 'b': 10}, {'id': 1, 'a': 'x', 'b': 20}]),
    (([], [{'id': 1}], 'id'), []),
])
def test_hash_join(args, expected):
    from hash_join import hash_join

    assert hash_join(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([('b', 5), ('a', 0), ('a', 10), ('a', 100), ('a', 15)], 30), [('a', 0, 15, 3), ('a', 100, 100, 1), ('b', 5, 5, 1)]),
    (([('a', 0), ('a', 30)], 30), [('a', 0, 30, 2)]),
    (([], 30), []),
    (([('a', 0), ('a', 20), ('a', 40), ('a', 60), ('a', 200), ('a', 220)], 30), [('a', 0, 60, 4), ('a', 200, 220, 2)]),
    (([('a', 0), ('b', 10), ('a', 50), ('b', 100), ('b', 120)], 30), [('a', 0, 0, 1), ('a', 50, 50, 1), ('b', 10, 10, 1), ('b', 100, 120, 2)]),
])
def test_sessionize(args, expected):
    from sessionize import sessionize

    assert sessionize(*args) == expected


def test_lru_cache():
    from lru_cache import LRUCache

    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1
    cache.put("c", 3)  # evicts b
    assert cache.get("b") is None
    cache.put("a", 9)  # an update counts as use
    cache.put("d", 4)  # evicts c
    assert (cache.get("a"), cache.get("c"), cache.get("d")) == (9, None, 4)


def test_rate_limiter():
    from rate_limiter import RateLimiter

    limiter = RateLimiter(limit=2, window=10)
    assert [limiter.allow("a", t) for t in (0, 1, 2, 9, 10, 11, 12)] == [
        True, True, False, False, True, True, False,
    ]
    assert limiter.allow("b", 2)


def test_pipeline():
    from pipeline import Pipeline

    # results flow downstream, whatever the order of registration
    loaded = []
    p = Pipeline()
    p.add_task("load", loaded.append, depends_on=["transform"])
    p.add_task("transform", lambda rows, rate: [r * rate for r in rows], depends_on=["extract", "rate"])
    p.add_task("extract", lambda: [1, 2])
    p.add_task("rate", lambda: 10)
    assert p.run() == dict.fromkeys(["load", "transform", "extract", "rate"], "success")
    assert loaded == [[10, 20]]

    # a failure skips everything downstream, and only that
    p = Pipeline()
    p.add_task("a", lambda: 1 / 0)
    p.add_task("b", lambda a: a, depends_on=["a"])
    p.add_task("c", lambda b: b, depends_on=["b"])
    p.add_task("d", lambda: 1)
    assert p.run() == {"a": "failed", "b": "skipped", "c": "skipped", "d": "success"}

    # bad graphs are rejected before anything runs
    ran = []
    p = Pipeline()
    p.add_task("ok", lambda: ran.append(1))
    with pytest.raises(ValueError):
        p.add_task("ok", lambda: None)
    p.add_task("x", lambda ok, y: y, depends_on=["ok", "y"])
    with pytest.raises(ValueError):
        p.run()  # y is unknown
    p.add_task("y", lambda x: x, depends_on=["x"])
    with pytest.raises(ValueError):
        p.run()  # cycle
    assert ran == []

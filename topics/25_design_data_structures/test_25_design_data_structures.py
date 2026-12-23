import pytest


def test_queue_with_stacks():
    from queue_with_stacks import QueueWithStacks

    queue = QueueWithStacks()
    assert queue.is_empty()
    queue.push(1)
    queue.push(2)
    assert queue.peek() == 1
    assert not queue.is_empty()
    assert queue.pop() == 1
    queue.push(3)
    assert not queue.is_empty()
    assert [queue.pop(), queue.pop()] == [2, 3]
    assert queue.is_empty()


def test_my_hash_map():
    import random

    from my_hash_map import MyHashMap

    mine, expected, rng = MyHashMap(), {}, random.Random(5)
    for step in range(2000):
        key = rng.randrange(40) * 1000  # many of these share a bucket
        action = rng.choice(["put", "put", "get", "remove"])
        if action == "put":
            mine.put(key, step)
            expected[key] = step
        elif action == "remove":
            mine.remove(key)
            expected.pop(key, None)
        assert mine.get(key) == expected.get(key, -1)
    assert all(mine.get(key) == value for key, value in expected.items())

    mine = MyHashMap()
    for key in range(3000):
        mine.put(key, key)
    for key in range(0, 3000, 3):
        mine.remove(key)
    assert [mine.get(key) for key in range(3000)] == [-1 if key % 3 == 0 else key for key in range(3000)]


def test_circular_queue():
    from circular_queue import CircularQueue

    queue = CircularQueue(3)
    assert (queue.front(), queue.rear(), queue.dequeue()) == (-1, -1, False)
    for n in (1, 2):
        assert queue.enqueue(n)
        assert (queue.front(), queue.rear()) == (1, n)
        assert not queue.is_full() and not queue.is_empty()
    assert [queue.enqueue(n) for n in (3, 4)] == [True, False]
    assert queue.is_full()
    assert (queue.front(), queue.rear()) == (1, 3)
    for n in (4, 5, 6, 7):  # go around the circle more than once
        assert queue.dequeue()
        assert queue.enqueue(n)
        assert (queue.front(), queue.rear()) == (n - 2, n)
    assert [queue.dequeue() for _ in range(4)] == [True, True, True, False]
    assert queue.is_empty()


def test_randomized_set():
    from randomized_set import RandomizedSet

    items = RandomizedSet()
    assert [items.insert(n) for n in (1, 2, 3, 2)] == [True, True, True, False]
    assert [items.remove(n) for n in (1, 1)] == [True, False]
    assert {items.get_random() for _ in range(200)} == {2, 3}
    assert items.insert(1)
    assert items.remove(3)
    assert {items.get_random() for _ in range(200)} == {1, 2}
    assert items.remove(1) and items.remove(2)
    assert items.insert(9)
    assert items.get_random() == 9


def test_time_map():
    from time_map import TimeMap

    prices = TimeMap()
    prices.set("pen", "10", 1)
    prices.set("pen", "12", 5)
    prices.set("ink", "99", 2)
    assert [prices.get("pen", t) for t in (0, 1, 3, 5, 100)] == ["", "10", "10", "12", "12"]
    assert prices.get("ink", 1) == ""
    assert prices.get("cap", 1) == ""


def test_my_calendar():
    from my_calendar import MyCalendar

    calendar = MyCalendar()
    requests = [(10, 20), (15, 25), (20, 30), (5, 10), (5, 6), (0, 100), (12, 13), (30, 31)]
    assert [calendar.book(*r) for r in requests] == [
        True, False, True, True, False, False, False, True,
    ]


@pytest.mark.parametrize("strings", [
    ["data", "engineer"],
    [],
    [""],
    ["", "", "a"],
    ["a,b", "4#x", "#", "12#", "new\nline", "\\", "naïve ☃"],
])
def test_string_codec(strings):
    from string_codec import StringCodec

    text = StringCodec().encode(strings)
    assert isinstance(text, str)
    assert StringCodec().decode(text) == strings

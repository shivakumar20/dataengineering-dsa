import itertools
import threading
import time

import pytest


def run_threads(*jobs, timeout=3):
    """Run each job in its own thread. Fail on a deadlock, and pass on errors from the threads."""
    errors = []

    def run(job):
        try:
            job()
        except BaseException as error:
            errors.append(error)

    threads = [threading.Thread(target=run, args=(job,), daemon=True) for job in jobs]
    for thread in threads:
        thread.start()
    deadline = time.monotonic() + timeout
    for thread in threads:
        thread.join(max(0, deadline - time.monotonic()))
    if errors:
        raise errors[0]
    assert not any(thread.is_alive() for thread in threads), "deadlock: a thread never finished"


@pytest.mark.parametrize("start_order", list(itertools.permutations(range(3))))
def test_print_in_order(start_order):
    from print_in_order import PrintInOrder

    printer, printed = PrintInOrder(), []
    jobs = [
        lambda: printer.first(lambda: printed.append("first")),
        lambda: printer.second(lambda: printed.append("second")),
        lambda: printer.third(lambda: printed.append("third")),
    ]
    run_threads(*(jobs[i] for i in start_order))
    assert printed == ["first", "second", "third"]


@pytest.mark.parametrize("n", [1, 2, 200])
def test_foo_bar(n):
    from foo_bar import FooBar

    printer, printed = FooBar(n), []
    run_threads(
        lambda: printer.bar(lambda: printed.append("bar")),
        lambda: printer.foo(lambda: printed.append("foo")),
    )
    assert printed == ["foo", "bar"] * n


def test_bounded_queue():
    from bounded_queue import BoundedQueue

    # put() must wait when the queue is full
    queue = BoundedQueue(2)
    stored = []

    def producer():
        for item in range(5):
            queue.put(item)
            stored.append(item)

    def consumer():
        time.sleep(0.2)  # the producer has had enough time to fill the queue
        assert (queue.size(), stored) == (2, [0, 1])
        assert [queue.get() for _ in range(5)] == [0, 1, 2, 3, 4]

    run_threads(producer, consumer)
    assert queue.size() == 0

    # nothing is lost or doubled with several threads on both sides
    queue, received = BoundedQueue(3), []
    run_threads(
        *[lambda start=start: [queue.put(start + i) for i in range(50)] for start in (0, 100, 200)],
        *[lambda: received.extend([queue.get() for _ in range(75)]) for _ in range(2)],
    )
    assert sorted(received) == [start + i for start in (0, 100, 200) for i in range(50)]


def test_fetch_all():
    from fetch_all import fetch_all

    lock, running, most = threading.Lock(), 0, 0

    def fetch(key):
        nonlocal running, most
        with lock:
            running += 1
            most = max(most, running)
        time.sleep(0.05)
        with lock:
            running -= 1
        if key == "bad":
            raise ConnectionError(key)
        return key.upper()

    keys = ["a", "b", "bad", "c", "d", "e"]
    results = []
    run_threads(lambda: results.extend(fetch_all(fetch, keys, 3)))
    assert results == ["A", "B", None, "C", "D", "E"]
    assert most == 3, f"{most} calls ran at the same time, expected 3"
    assert fetch_all(fetch, [], 3) == []

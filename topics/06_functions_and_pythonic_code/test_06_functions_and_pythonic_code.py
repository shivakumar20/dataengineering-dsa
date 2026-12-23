import pytest


def test_make_counter():
    from closures_and_decorators import make_counter

    a, b = make_counter(), make_counter()
    assert [a(), a(), a()] == [1, 2, 3]
    assert b() == 1


def test_call_logger():
    from closures_and_decorators import call_logger

    log = []

    @call_logger(log)
    def add(a, b=1):
        """Add."""
        return a + b

    assert add(2, b=3) == 5
    assert add(2) == 3
    assert log == ["add", "add"]
    assert (add.__name__, add.__doc__) == ("add", "Add.")


def test_retry():
    from closures_and_decorators import retry

    calls = []

    @retry(3)
    def flaky(fail_until):
        calls.append(1)
        if len(calls) < fail_until:
            raise ConnectionError(len(calls))
        return "ok"

    assert flaky(3) == "ok"
    assert len(calls) == 3
    calls.clear()
    with pytest.raises(ConnectionError):
        flaky(99)
    assert len(calls) == 3


def test_memoize():
    from closures_and_decorators import memoize

    calls = []

    @memoize
    def square(n):
        calls.append(n)
        return n * n

    assert [square(4), square(4), square(5)] == [16, 16, 25]
    assert calls == [4, 5]


def test_read_in_batches():
    from itertools import count

    from generators import read_in_batches

    assert list(read_in_batches(iter(range(5)), 2)) == [[0, 1], [2, 3], [4]]
    assert list(read_in_batches([], 2)) == []
    assert next(iter(read_in_batches(count(), 3))) == [0, 1, 2]  # must be lazy


def test_running_total():
    from itertools import count

    from generators import running_total

    assert list(running_total([1, 2, 3])) == [1, 3, 6]
    assert next(iter(running_total(count(5)))) == 5  # must be lazy


def test_parse_valid_rows():
    from generators import parse_valid_rows

    lines = ["alice, 10.5\n", "bad row", "bob,abc", " ,3", "carol,7", "a,1,2", ""]
    assert list(parse_valid_rows(lines)) == [("alice", 10.5), ("carol", 7.0)]


def test_safe_divide():
    from files_and_errors import safe_divide

    assert safe_divide(7, 2) == 3.5
    assert safe_divide(1, 0) is None
    with pytest.raises(TypeError):
        safe_divide("1", 2)


def test_total_by_category(tmp_path):
    from files_and_errors import total_by_category

    path = tmp_path / "sales.csv"
    path.write_text("category,amount\nfood,10\ntoys,5.5\nfood,2\ntoys,n/a\n")
    assert total_by_category(path) == {"food": 12.0, "toys": 5.5}


def test_json_lines_to_dicts(tmp_path):
    from files_and_errors import json_lines_to_dicts

    path = tmp_path / "events.jsonl"
    path.write_text('{"id": 1}\nnot json\n\n{"id": 2}\n')
    assert json_lines_to_dicts(path) == ([{"id": 1}, {"id": 2}], [2])


def test_transaction():
    from files_and_errors import Transaction

    table = {"a": 1}
    with Transaction(table):
        table["b"] = 2
    assert table == {"a": 1, "b": 2}
    with pytest.raises(RuntimeError):
        with Transaction(table):
            table["a"] = 99
            del table["b"]
            raise RuntimeError
    assert table == {"a": 1, "b": 2}

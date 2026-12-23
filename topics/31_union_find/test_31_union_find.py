import pytest


def test_union_find():
    from union_find import UnionFind

    groups = UnionFind(6)
    assert groups.count == 6
    assert [groups.union(a, b) for a, b in [(0, 1), (2, 3), (1, 0), (1, 3), (0, 2)]] == [
        True, True, False, True, False,
    ]
    assert groups.count == 3
    assert len({groups.find(x) for x in (0, 1, 2, 3)}) == 1
    assert len({groups.find(x) for x in (0, 4, 5)}) == 3

    chain = UnionFind(100_000)  # must not hit the recursion limit
    for i in range(99_999):
        chain.union(i + 1, i)
    assert chain.find(99_999) == chain.find(0)
    assert chain.count == 1


@pytest.mark.parametrize("args, expected", [
    (([[1, 1, 0], [1, 1, 0], [0, 0, 1]],), 2),
    (([[1, 0, 0], [0, 1, 0], [0, 0, 1]],), 3),
    (([[1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 1, 1], [1, 0, 1, 1]],), 1),
    (([[1]],), 1),
])
def test_count_provinces(args, expected):
    from count_provinces import count_provinces

    assert count_provinces(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[1, 2], [1, 3], [2, 3]],), [2, 3]),
    (([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]],), [1, 4]),
    (([[1, 2], [2, 3], [1, 3], [3, 4]],), [1, 3]),
])
def test_redundant_connection(args, expected):
    from redundant_connection import redundant_connection

    assert redundant_connection(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([['Ravi', 'r1@x', 'r2@x'], ['Ravi', 'r3@x'], ['Ravi', 'r2@x', 'r4@x'], ['Mia', 'm@x']],), [['Mia', 'm@x'], ['Ravi', 'r1@x', 'r2@x', 'r4@x'], ['Ravi', 'r3@x']]),
    (([['A', '1@x'], ['A', '2@x'], ['A', '1@x', '2@x']],), [['A', '1@x', '2@x']]),
    (([['Ana', 'z@x', 'b@x'], ['Ana', 'b@x', 'a@x']],), [['Ana', 'a@x', 'b@x', 'z@x']]),
])
def test_accounts_merge(args, expected):
    from accounts_merge import accounts_merge

    assert sorted(accounts_merge(*args)) == sorted(expected)

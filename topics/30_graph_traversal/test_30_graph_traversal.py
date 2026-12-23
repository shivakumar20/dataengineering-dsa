import pytest


@pytest.mark.parametrize("args, expected", [
    (([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2), [[2, 2, 2], [2, 2, 0], [2, 0, 1]]),
    (([[0, 0]], 0, 0, 0), [[0, 0]]),
    (([[1, 2], [2, 1]], 0, 0, 5), [[5, 2], [2, 1]]),
    (([[1, 1, 0, 1]], 0, 1, 3), [[3, 3, 0, 1]]),
])
def test_flood_fill(args, expected):
    from flood_fill import flood_fill

    assert flood_fill(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([['1', '1', '0'], ['0', '1', '0'], ['1', '0', '1']],), 3),
    (([['1', '1'], ['1', '1']],), 1),
    (([['0']],), 0),
    (([['1', '0', '1']],), 2),
])
def test_num_islands(args, expected):
    from num_islands import num_islands

    assert num_islands(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[2, 1, 1], [1, 1, 0], [0, 1, 1]],), 4),
    (([[2, 1, 1], [0, 1, 1], [1, 0, 1]],), -1),
    (([[0, 2]],), 0),
    (([[0]],), 0),
    (([[2, 1, 1, 1, 2]],), 2),
])
def test_oranges_rotting(args, expected):
    from oranges_rotting import oranges_rotting

    assert oranges_rotting(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[0, 1], [1, 0]],), 2),
    (([[0, 0, 0], [1, 1, 0], [1, 1, 0]],), 4),
    (([[1, 0], [0, 0]],), -1),
    (([[0]],), 1),
    (([[0, 1, 1], [1, 1, 1], [1, 1, 0]],), -1),
    (([[0, 1, 1], [0, 1, 1], [0, 0, 0]],), 4),
    (([[0, 1, 0, 0, 0], [0, 1, 0, 1, 0], [0, 1, 0, 1, 0], [1, 0, 1, 1, 0]],), 10),
    (([[0, 0, 0, 1], [1, 1, 1, 0], [0, 0, 0, 1], [0, 1, 1, 1], [0, 0, 0, 0]],), 10),
])
def test_shortest_path_grid(args, expected):
    from shortest_path_grid import shortest_path_grid

    assert shortest_path_grid(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([('raw', 'clean'), ('clean', 'sales'), ('clean', 'users'), ('sales', 'report'), ('x', 'y')], 'clean'), ['report', 'sales', 'users']),
    (([('a', 'b'), ('b', 'c'), ('c', 'a')], 'a'), ['b', 'c']),
    (([('a', 'b')], 'b'), []),
    (([], 'a'), []),
])
def test_downstream_tables(args, expected):
    from downstream_tables import downstream_tables

    assert downstream_tables(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([[1, 3], [0, 2], [1, 3], [0, 2]],), True),
    (([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]],), False),
    (([[], [2], [1]],), True),
    (([[1], [0], [3, 4], [2, 4], [2, 3]],), False),
    (([[1, 4], [0, 2], [1, 3], [2, 4], [3, 0]],), False),
    (([[1, 5], [0, 2], [1, 3], [2, 4], [3, 5], [4, 0]],), True),
])
def test_is_bipartite(args, expected):
    from is_bipartite import is_bipartite

    assert is_bipartite(*args) == expected


@pytest.mark.parametrize("neighbours", [[[2, 4], [1, 3], [2, 4], [1, 3]], [[2], [1]], [[]], []])
def test_clone_graph(neighbours):
    from clone_graph import clone_graph
    from graph_node import all_nodes, build_graph

    original = build_graph(neighbours)
    copy = clone_graph(original)
    old, new = all_nodes(original), all_nodes(copy)
    assert [(n.val, [m.val for m in n.neighbors]) for n in new] == [
        (n.val, [m.val for m in n.neighbors]) for n in old
    ]
    assert not {id(n) for n in old} & {id(n) for n in new}, "a node is shared"


@pytest.mark.parametrize("args, expected", [
    (('cat', 'dog', ['cot', 'cog', 'dog', 'cut']), 4),
    (('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log', 'cog']), 5),
    (('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log']), 0),
    (('a', 'c', ['a', 'b', 'c']), 2),
    (('hit', 'cog', ['hot', 'cog']), 0),
])
def test_ladder_length(args, expected):
    from ladder_length import ladder_length

    assert ladder_length(*args) == expected

import pytest


@pytest.mark.parametrize("values, expected", [
    ([3, 9, 20, None, None, 15, 7], 3), ([1, None, 2], 2), ([1], 1), ([], 0),
])
def test_max_depth(values, expected):
    from max_depth import max_depth
    from tree_node import build_tree

    assert max_depth(build_tree(values)) == expected


@pytest.mark.parametrize("values, expected", [
    ([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1]), ([1, 2], [1, None, 2]), ([], []),
])
def test_invert_tree(values, expected):
    from invert_tree import invert_tree
    from tree_node import build_tree, tree_to_list

    assert tree_to_list(invert_tree(build_tree(values))) == expected


@pytest.mark.parametrize("values, target, expected", [
    ([5, 4, 8, 11, None, 13, 4, 7, 2], 22, True),
    ([1, 2, 3], 5, False),
    ([1, 2], 1, False),  # 1 is not a leaf
    ([-2, None, -3], -5, True),
    ([], 0, False),
])
def test_has_path_sum(values, target, expected):
    from has_path_sum import has_path_sum
    from tree_node import build_tree

    assert has_path_sum(build_tree(values), target) == expected


@pytest.mark.parametrize("values, expected", [
    ([1, 2, 3, 4, 5], 3),
    ([1, 2, None, 3, 4, 5, None, None, 6], 4),  # the longest path avoids the root
    ([1, 2], 1),
    ([1], 0),
])
def test_diameter(values, expected):
    from diameter import diameter
    from tree_node import build_tree

    assert diameter(build_tree(values)) == expected


@pytest.mark.parametrize("values, expected", [
    ([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]]), ([1], [[1]]), ([], []),
])
def test_level_order(values, expected):
    from level_order import level_order
    from tree_node import build_tree

    assert level_order(build_tree(values)) == expected


@pytest.mark.parametrize("values, expected", [
    ([2, 1, 3], True),
    ([5, 1, 4, None, None, 3, 6], False),
    ([5, 4, 6, None, None, 3, 7], False),  # 3 is on the right of 5
    ([2, 2], False),
    ([2, None, 2], False),
    ([3, 1, 5, 0, 2, 4, 6], True),
    ([0], True),
])
def test_is_valid_bst(values, expected):
    from is_valid_bst import is_valid_bst
    from tree_node import build_tree

    assert is_valid_bst(build_tree(values)) == expected


@pytest.mark.parametrize("values", [[3, 1, 4, None, 2], [5, 3, 6, 2, 4, None, None, 1], [1]])
def test_kth_smallest(values):
    from kth_smallest import kth_smallest
    from tree_node import build_tree

    in_order = sorted(value for value in values if value is not None)
    for k, expected in enumerate(in_order, start=1):
        assert kth_smallest(build_tree(values), k) == expected


@pytest.mark.parametrize("p, q, expected", [(5, 1, 3), (5, 4, 5), (6, 4, 5), (7, 8, 3), (0, 8, 1)])
def test_lowest_common_ancestor(p, q, expected):
    from lowest_common_ancestor import lowest_common_ancestor
    from tree_node import build_tree, find_node

    root = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    found = lowest_common_ancestor(root, find_node(root, p), find_node(root, q))
    assert found is find_node(root, expected)


@pytest.mark.parametrize("values", [
    [1, 2, 3, None, None, 4, 5], [-10, None, 25, 25, -3], [7], [], [1, 1, None, 1, None, 1],
])
def test_tree_codec(values):
    from tree_codec import TreeCodec
    from tree_node import build_tree, tree_to_list

    text = TreeCodec().serialize(build_tree(values))
    assert isinstance(text, str)
    assert tree_to_list(TreeCodec().deserialize(text)) == values


@pytest.mark.parametrize("args, expected", [
    (({'id': 1, 'user': {'name': 'Asha', 'city': 'Pune'}},), {'id': 1, 'user.name': 'Asha', 'user.city': 'Pune'}),
    (({'tags': ['a', 'b']},), {'tags.0': 'a', 'tags.1': 'b'}),
    (({'a': {'b': [{'c': 1}, {'c': None}]}, 'd': {}, 'e': []},), {'a.b.0.c': 1, 'a.b.1.c': None, 'd': {}, 'e': []}),
    (({},), {}),
])
def test_flatten_json(args, expected):
    from flatten_json import flatten_json

    assert flatten_json(*args) == expected

import pytest


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 2, 3, 1, 1],), {1: 3, 2: 2, 3: 1}),
    (('aab',), {'a': 2, 'b': 1}),
    (([],), {}),
])
def test_count_items(args, expected):
    from dict_counting import count_items

    assert count_items(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('the cat sat on the mat',), {'the': 2, 'cat': 1, 'sat': 1, 'on': 1, 'mat': 1}),
    (('',), {}),
])
def test_word_frequency(args, expected):
    from dict_counting import word_frequency

    assert word_frequency(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 3, 2, 3, 4, 3],), 3),
    (([2, 1, 1, 2],), 2),
    (('success',), 's'),
    (([],), None),
])
def test_most_frequent(args, expected):
    from dict_counting import most_frequent

    assert most_frequent(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('aabbcdeff',), 'c'),
    (('aabb',), None),
    (('',), None),
])
def test_first_unique_char(args, expected):
    from dict_counting import first_unique_char

    assert first_unique_char(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((['data', 'ai', 'python', 'ml'],), {4: ['data'], 2: ['ai', 'ml'], 6: ['python']}),
    (([],), {}),
])
def test_group_by_length(args, expected):
    from dict_counting import group_by_length

    assert group_by_length(*args) == expected


@pytest.mark.parametrize("args, expected", [
    ((['a', 'b'], [1, 2]), {'a': 1, 'b': 2}),
    ((['a', 'b', 'c'], [1]), {'a': 1}),
])
def test_dict_from_lists(args, expected):
    from dict_operations import dict_from_lists

    assert dict_from_lists(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (({'a': 1, 'b': 2},), {1: 'a', 2: 'b'}),
    (({'a': 1, 'b': 1},), {1: 'b'}),
])
def test_invert_dict(args, expected):
    from dict_operations import invert_dict

    assert invert_dict(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (({'a': 1, 'b': 1, 'c': 2},), {1: ['a', 'b'], 2: ['c']}),
    (({},), {}),
])
def test_invert_dict_grouped(args, expected):
    from dict_operations import invert_dict_grouped

    assert invert_dict_grouped(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (({'a': 2, 'b': 3}, {'a': 1, 'c': 4}), {'a': 3, 'b': 3, 'c': 4}),
    (({}, {'x': 1}), {'x': 1}),
])
def test_merge_sum(args, expected):
    from dict_operations import merge_sum

    assert merge_sum(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (({'a': 3, 'b': 1, 'c': 2},), [('b', 1), ('c', 2), ('a', 3)]),
    (({},), []),
])
def test_sort_by_value(args, expected):
    from dict_operations import sort_by_value

    assert sort_by_value(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (({'a': 1, 'b': 2}, 'a'), {'b': 2}),
    (({'x': 1}, 'z'), {'x': 1}),
])
def test_without_key(args, expected):
    from dict_operations import without_key

    assert without_key(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (({},), True),
    (({'a': None},), False),
])
def test_is_empty_dict(args, expected):
    from dict_queries import is_empty_dict

    assert is_empty_dict(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (({'x': 1, 'y': 2, 'z': 3}, {'z': 6, 'y': 5}), ['y', 'z']),
    (({'a': 1}, {}), []),
])
def test_common_keys(args, expected):
    from dict_queries import common_keys

    assert common_keys(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (({'a': 1, 'b': 2},), True),
    (({'a': 1, 'b': 1},), False),
    (({},), True),
])
def test_has_unique_values(args, expected):
    from dict_queries import has_unique_values

    assert has_unique_values(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (({'a': 10, 'b': 25, 'c': 15},), 'b'),
    (({'x': 7, 'y': 3, 'z': 7},), 'x'),
    (({},), None),
])
def test_key_of_max(args, expected):
    from dict_queries import key_of_max

    assert key_of_max(*args) == expected

import pytest


@pytest.mark.parametrize("values, expected", [
    ([1, 2, 3, 4, 5], [3, 4, 5]),
    ([1, 2, 3, 4], [3, 4]),
    ([1, 2], [2]),
    ([7], [7]),
])
def test_middle_node(values, expected):
    from list_node import from_list, to_list
    from middle_node import middle_node

    assert to_list(middle_node(from_list(values))) == expected


@pytest.mark.parametrize("values, back_to", [
    ([3, 2, 0, 4], 1), ([1, 2], 0), ([1], 0), ([1, 1, 1], None), ([1], None), ([], None),
])
def test_has_cycle(values, back_to):
    from has_cycle import has_cycle
    from list_node import from_list

    assert has_cycle(from_list(values, back_to)) is (back_to is not None)


@pytest.mark.parametrize("values, back_to", [
    ([3, 2, 0, 4], 1), ([1, 2], 0), ([1], 0), ([1, 2, 3, 4, 5], 4), ([1, 2], None), ([], None),
])
def test_cycle_start(values, back_to):
    from cycle_start import cycle_start
    from list_node import from_list

    head = from_list(values, back_to)
    expected = head if back_to is not None else None
    for _ in range(back_to or 0):
        expected = expected.next
    assert cycle_start(head) is expected


@pytest.mark.parametrize("args, expected", [
    ((19,), True),
    ((2,), False),
    ((1,), True),
    ((7,), True),
    ((4,), False),
])
def test_is_happy(args, expected):
    from is_happy import is_happy

    assert is_happy(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 3, 4, 2, 2],), 2),
    (([3, 1, 3, 4, 2],), 3),
    (([3, 3, 3, 3],), 3),
    (([1, 1],), 1),
])
def test_find_duplicate(args, expected):
    from find_duplicate import find_duplicate

    assert find_duplicate(*args) == expected


@pytest.mark.parametrize("values, n, expected", [
    ([1, 2, 3, 4, 5], 2, [1, 2, 3, 5]),
    ([1, 2], 2, [2]),
    ([1, 2], 1, [1]),
    ([1], 1, []),
])
def test_remove_nth_from_end(values, n, expected):
    from list_node import from_list, to_list
    from remove_nth_from_end import remove_nth_from_end

    assert to_list(remove_nth_from_end(from_list(values), n)) == expected


@pytest.mark.parametrize("values", [[1, 2, 3, 4], [1, 2], [1], []])
def test_reverse_linked_list(values):
    from list_node import from_list, to_list
    from reverse_linked_list import reverse_linked_list

    assert to_list(reverse_linked_list(from_list(values))) == values[::-1]


@pytest.mark.parametrize("values, left, right, expected", [
    ([1, 2, 3, 4, 5], 2, 4, [1, 4, 3, 2, 5]),
    ([1, 2, 3], 1, 3, [3, 2, 1]),
    ([1, 2, 3], 2, 3, [1, 3, 2]),
    ([5], 1, 1, [5]),
])
def test_reverse_between(values, left, right, expected):
    from list_node import from_list, to_list
    from reverse_between import reverse_between

    assert to_list(reverse_between(from_list(values), left, right)) == expected


@pytest.mark.parametrize("a, b", [([1, 4, 6], [2, 4]), ([], []), ([], [0]), ([5], [1, 2]), ([1, 1], [1])])
def test_merge_two_lists(a, b):
    from list_node import from_list, to_list
    from merge_two_lists import merge_two_lists

    assert to_list(merge_two_lists(from_list(a), from_list(b))) == sorted(a + b)

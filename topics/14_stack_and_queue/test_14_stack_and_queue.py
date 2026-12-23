import pytest


@pytest.mark.parametrize("args, expected", [
    (('()[]{}',), True),
    (('(]',), False),
    (('([)]',), False),
    (('((',), False),
    ((')',), False),
    (('',), True),
])
def test_is_valid_parentheses(args, expected):
    from is_valid_parentheses import is_valid_parentheses

    assert is_valid_parentheses(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('lee(t(c)o)de)',), 'lee(t(c)o)de'),
    (('a)b(c)d',), 'ab(c)d'),
    (('))((',), ''),
    (('(a(b)',), 'a(b)'),
])
def test_min_remove_to_valid(args, expected):
    from min_remove_to_valid import min_remove_to_valid

    assert min_remove_to_valid(*args) == expected


def test_min_stack():
    from min_stack import MinStack

    stack = MinStack()
    for value in (-2, 0, -3, -3):
        stack.push(value)
    assert stack.get_min() == -3
    assert stack.pop() == -3
    assert stack.get_min() == -3
    stack.pop()
    assert (stack.top(), stack.get_min()) == (0, -2)

    stack = MinStack()
    for value, smallest in ((5, 5), (1, 1), (4, 1), (3, 1), (0, 0)):
        stack.push(value)
        assert stack.get_min() == smallest
    assert (stack.pop(), stack.pop()) == (0, 3)
    assert (stack.top(), stack.get_min()) == (4, 1)


@pytest.mark.parametrize("args, expected", [
    ((['2', '1', '+', '3', '*'],), 9),
    ((['4', '13', '5', '/', '+'],), 6),
    ((['-7', '2', '/'],), -3),
    ((['5'],), 5),
    ((['6', '2', '-'],), 4),
])
def test_evaluate_rpn(args, expected):
    from evaluate_rpn import evaluate_rpn

    assert evaluate_rpn(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (('3[a]2[bc]',), 'aaabcbc'),
    (('3[a2[c]]',), 'accaccacc'),
    (('abc',), 'abc'),
    (('10[x]y',), 'xxxxxxxxxxy'),
    (('2[abc]3[cd]ef',), 'abcabccdcdcdef'),
])
def test_decode_string(args, expected):
    from decode_string import decode_string

    assert decode_string(*args) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7]),
    (([1], 1), [1]),
    (([9, 8, 7], 2), [9, 8]),
    (([9, 1, 3, 2, 5, 4], 3), [9, 3, 5, 5]),
    (([5, 4, 3, 2, 1], 2), [5, 4, 3, 2]),
])
def test_max_sliding_window(args, expected):
    from max_sliding_window import max_sliding_window

    assert max_sliding_window(*args) == expected

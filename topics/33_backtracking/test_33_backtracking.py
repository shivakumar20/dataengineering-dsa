import pytest


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 3],), [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]),
    (([],), [[]]),
    (([5],), [[], [5]]),
])
def test_subsets(args, expected):
    from subsets import subsets

    assert sorted(sorted(group) for group in subsets(*args)) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 2],), [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]),
    (([0],), [[], [0]]),
    (([3, 3, 3],), [[], [3], [3, 3], [3, 3, 3]]),
    (([4, 1, 4],), [[], [1], [1, 4], [1, 4, 4], [4], [4, 4]]),
])
def test_subsets_with_dup(args, expected):
    from subsets_with_dup import subsets_with_dup

    assert sorted(sorted(group) for group in subsets_with_dup(*args)) == expected


@pytest.mark.parametrize("args, expected", [
    (([1, 2, 3],), [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]),
    (([1],), [[1]]),
    (([0, 1],), [[0, 1], [1, 0]]),
])
def test_permutations(args, expected):
    from permutations import permutations

    assert sorted(permutations(*args)) == sorted(expected)


@pytest.mark.parametrize("args, expected", [
    (([2, 3, 6, 7], 7), [[2, 2, 3], [7]]),
    (([2, 3, 5], 8), [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
    (([2], 1), []),
])
def test_combination_sum(args, expected):
    from combination_sum import combination_sum

    assert sorted(sorted(group) for group in combination_sum(*args)) == expected


@pytest.mark.parametrize("args, expected", [
    (('23',), ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']),
    (('',), []),
    (('9',), ['w', 'x', 'y', 'z']),
])
def test_letter_combinations(args, expected):
    from letter_combinations import letter_combinations

    assert sorted(letter_combinations(*args)) == sorted(expected)


@pytest.mark.parametrize("args, expected", [
    ((3,), ['((()))', '(()())', '(())()', '()(())', '()()()']),
    ((1,), ['()']),
])
def test_generate_parentheses(args, expected):
    from generate_parentheses import generate_parentheses

    assert sorted(generate_parentheses(*args)) == sorted(expected)


@pytest.mark.parametrize("args, expected", [
    (([['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']], 'ABCCED'), True),
    (([['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']], 'SEE'), True),
    (([['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']], 'ABCB'), False),
    (([['a']], 'a'), True),
    (([['a', 'a']], 'aaa'), False),
])
def test_word_search(args, expected):
    from word_search import word_search

    assert word_search(*args) == expected


def test_solve_n_queens():
    from solve_n_queens import solve_n_queens

    assert sorted(solve_n_queens(4)) == [["..Q.", "Q...", "...Q", ".Q.."], [".Q..", "...Q", "Q...", "..Q."]]
    assert solve_n_queens(1) == [["Q"]]
    assert solve_n_queens(3) == []
    assert len(solve_n_queens(6)) == 4

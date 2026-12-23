# 🆕 Backtracking & Subsets

**For data engineering: low.** Learn `subsets` and `permutations`; keep the rest for general coding rounds.

**Spot it:** "all combinations", "every way to", "generate", and a small input (n up to about 15).

**Idea:** build the answer one choice at a time. Choose, go deeper, then *undo* the choice and try the next one.

```text
explore(path):
    if path is complete: save a copy of it and return
    for each choice that is allowed now:
        add it to path
        explore(path)
        remove it again
```

For every problem, answer three questions: What is one choice? When is the path complete? Which choices can I rule out early?

**Repeated values in the input?** Sort it, then skip a value that equals the one before it *at the same level*.

**Cost:** 2^n subsets, n! permutations. It is fine only because n is small.

**Watch out:** save `path[:]`, not `path`. Otherwise every saved answer is the same list, and it ends up empty.

At work, use `itertools`: `combinations`, `permutations`, `product`.

## Problems

| Problem | Function | Online |
|---|---|---|
| [Subsets](subsets.py) | `subsets` | [LeetCode 78](https://leetcode.com/problems/subsets/) Medium |
| [Subsets II](subsets_with_dup.py) | `subsets_with_dup` | [LeetCode 90](https://leetcode.com/problems/subsets-ii/) Medium |
| [Permutations](permutations.py) | `permutations` | [LeetCode 46](https://leetcode.com/problems/permutations/) Medium |
| [Combination Sum](combination_sum.py) | `combination_sum` | [LeetCode 39](https://leetcode.com/problems/combination-sum/) Medium |
| [Letter Combinations of a Phone Number](letter_combinations.py) | `letter_combinations` | [LeetCode 17](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) Medium |
| [Generate Parentheses](generate_parentheses.py) | `generate_parentheses` | [LeetCode 22](https://leetcode.com/problems/generate-parentheses/) Medium |
| [Word Search](word_search.py) | `word_search` | [LeetCode 79](https://leetcode.com/problems/word-search/) Medium |
| [N-Queens](solve_n_queens.py) | `solve_n_queens` | [LeetCode 51](https://leetcode.com/problems/n-queens/) Hard |

Check your work from the repo root:

```bash
uv run pytest topics/33_backtracking
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>subsets</code></summary>For each number there are two choices: in or out.</details>
<details><summary><code>subsets_with_dup</code></summary>Sort first. At one level, using the second 2 after skipping the first gives nothing new.</details>
<details><summary><code>permutations</code></summary>A choice is any number that is not in the path yet.</details>
<details><summary><code>combination_sum</code></summary>To avoid [2, 3] and [3, 2], never go back to an earlier candidate.</details>
<details><summary><code>letter_combinations</code></summary>One level per digit. The choices are the letters on that key.</details>
<details><summary><code>generate_parentheses</code></summary>When may you add '('? When may you add ')'? Follow the rules and nothing invalid ever appears.</details>
<details><summary><code>word_search</code></summary>Mark a cell while it is on your path, and free it again on the way back.</details>
<details><summary><code>solve_n_queens</code></summary>One queen per row. Three sets tell you at once whether a column or diagonal is taken: col, row - col, row + col.</details>

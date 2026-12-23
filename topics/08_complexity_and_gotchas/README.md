# Complexity & Common Gotchas

Every coding round ends with "what is the time and space complexity?". Practise until it is automatic.

**Work it out**
1. Steps one after another: add, and keep the largest.
2. Loops inside loops: multiply.
3. Halving each time: O(log n).
4. Two pointers that only move forward: O(n) in total, even with a `while` inside a `for`.
5. Recursion: number of calls x work per call. Its call stack counts as space.

**Input size tells you the target**

| n up to | Aim for |
|---|---|
| 20 | O(2^n) |
| 1,000 | O(n^2) |
| 100,000 | O(n log n) |
| 1,000,000+ | O(n) |

**Before you say "done":** empty input, one element, all equal, negatives, duplicates, already sorted.

**In the room:** clarify, give the brute force, improve it, code while talking, trace an example, state the complexity.

## Problems

| Problem | File | Online |
|---|---|---|
| `complexity_quiz` | [complexity_quiz.py](complexity_quiz.py) | - |
| `add_item` | [fix_the_bug.py](fix_the_bug.py) | - |
| `make_grid` | [fix_the_bug.py](fix_the_bug.py) | - |
| `drop_evens` | [fix_the_bug.py](fix_the_bug.py) | - |
| `make_multipliers` | [fix_the_bug.py](fix_the_bug.py) | - |
| `truncating_divide` | [fix_the_bug.py](fix_the_bug.py) | [LeetCode 29](https://leetcode.com/problems/divide-two-integers/) Medium, similar |
| `nearly_equal` | [fix_the_bug.py](fix_the_bug.py) | - |
| `copy_config` | [fix_the_bug.py](fix_the_bug.py) | - |

*similar*: the same idea in another task.

Check your work from the repo root:

```bash
uv run pytest topics/08_complexity_and_gotchas
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>add_item</code></summary>Default values are created once, when the function is defined. And is an empty list the same as no list?</details>
<details><summary><code>make_multipliers</code></summary>The lambda looks i up when it is called, not when it is created.</details>

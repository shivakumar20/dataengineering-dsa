# 🆕 Cyclic Sort

**For data engineering: low.** A neat trick for "which IDs are missing?" when the IDs run from 1 to n.

**Spot it:** n numbers in the range 1..n, the words "missing" or "duplicate", and O(1) extra space.

**Idea:** every number has a home: value v belongs at index v - 1. Swap each number to its home. Then walk once more: a seat with the wrong number tells you what is missing, and who is there twice.

Example `[3, 1, 2]`: swap 3 to index 2 and you get `[2, 1, 3]`; swap 2 to index 1 and you get `[1, 2, 3]`.

**Why O(n):** every swap brings at least one number home for good, so there are at most n swaps.

**Watch out:** if the home already holds the same value, do not swap, or you will loop forever. And without the O(1) rule, a set is simpler ([topic 05](../05_sets/)).

## Problems

| Problem | Function | Online |
|---|---|---|
| [Cyclic Sort](cyclic_sort.py) | `cyclic_sort` | [GFG](https://www.geeksforgeeks.org/problems/rearrange-an-array-such-that-arri-i3618/1) Easy, similar |
| [Find All Duplicates](find_all_duplicates.py) | `find_all_duplicates` | [LeetCode 442](https://leetcode.com/problems/find-all-duplicates-in-an-array/) Medium |
| [Set Mismatch](set_mismatch.py) | `set_mismatch` | [LeetCode 645](https://leetcode.com/problems/set-mismatch/) Easy |
| [First Missing Positive](first_missing_positive.py) | `first_missing_positive` | [LeetCode 41](https://leetcode.com/problems/first-missing-positive/) Hard |

*similar*: the same idea in another task.

Check your work from the repo root:

```bash
uv run pytest topics/35_cyclic_sort
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>cyclic_sort</code></summary>Move on to the next index only when the right number sits at this one.</details>
<details><summary><code>find_all_duplicates</code></summary>Sort cyclically, then look at who sits in the wrong seat.</details>
<details><summary><code>set_mismatch</code></summary>After a cyclic sort, only one seat is wrong. The number on it and the seat itself are the two answers.</details>
<details><summary><code>first_missing_positive</code></summary>The answer is between 1 and n + 1, so only the values 1..n need a home.</details>

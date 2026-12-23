# Sets

Sets answer one question very fast: *have I seen this before?*

**Know before you start**
- `x in some_set` is O(1); `x in some_list` is O(n). Inside a loop that is the difference between O(n) and O(n^2).
- `a & b` both, `a | b` either, `a - b` only in a, `a ^ b` in exactly one.
- `{}` is an empty **dict**. An empty set is `set()`.
- Sets have no order. To dedupe and keep order: `dict.fromkeys(items)`, or a loop with a `seen` set.

This is also how you reconcile two tables: missing rows, extra rows, matching rows.

## Problems

| Problem | File | Online |
|---|---|---|
| `dedupe_keep_order` | [set_dedup.py](set_dedup.py) | [GFG](https://www.geeksforgeeks.org/problems/remove-duplicates-from-unsorted-array4141/1) Easy |
| `find_duplicates` | [set_dedup.py](set_dedup.py) | [GFG](https://www.geeksforgeeks.org/problems/find-duplicates-in-an-array/1) Easy |
| `appear_once` | [set_dedup.py](set_dedup.py) | [LeetCode 1748](https://leetcode.com/problems/sum-of-unique-elements/) Easy, similar |
| `count_unique_words` | [set_dedup.py](set_dedup.py) | [HackerRank](https://www.hackerrank.com/challenges/py-set-add/problem) Easy, similar |
| `intersection` | [set_comparison.py](set_comparison.py) | [LeetCode 349](https://leetcode.com/problems/intersection-of-two-arrays/) Easy |
| `union` | [set_comparison.py](set_comparison.py) | [GFG](https://www.geeksforgeeks.org/problems/union-of-two-arrays3538/1) Easy |
| `difference` | [set_comparison.py](set_comparison.py) | [GFG](https://www.geeksforgeeks.org/problems/in-first-but-second5423/1) Easy · [LeetCode 2215](https://leetcode.com/problems/find-the-difference-of-two-arrays/) Easy, similar |
| `symmetric_difference` | [set_comparison.py](set_comparison.py) | [HackerRank](https://www.hackerrank.com/challenges/symmetric-difference/problem) Easy |
| `is_subset` | [set_comparison.py](set_comparison.py) | [HackerRank](https://www.hackerrank.com/challenges/py-check-subset/problem) Easy |
| `are_disjoint` | [set_comparison.py](set_comparison.py) | [GFG](https://www.geeksforgeeks.org/problems/check-for-disjoint-sets-or-arrays/1) Easy |
| `same_elements` | [set_comparison.py](set_comparison.py) | [LeetCode 2506](https://leetcode.com/problems/count-pairs-of-similar-strings/) Easy, similar |
| `common_to_all` | [set_comparison.py](set_comparison.py) | [LeetCode 2248](https://leetcode.com/problems/intersection-of-multiple-arrays/) Easy |
| `in_at_least_two` | [set_comparison.py](set_comparison.py) | [LeetCode 2032](https://leetcode.com/problems/two-out-of-three/) Easy |
| `missing_numbers` | [set_comparison.py](set_comparison.py) | [LeetCode 448](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/) Easy |

*similar*: the same idea in another task.

Check your work from the repo root:

```bash
uv run pytest topics/05_sets
```

# Sorting & Custom Order

**Spot it:** "order by", "arrange", "rank", or a hard problem that gets easy once the data is in order.

**Tools**
- `key=lambda r: (-r.score, r.name)`: score descending, then name ascending.
- Sorting is **stable**: equal items keep their order. Sort by the minor key first, then the major one.
- `functools.cmp_to_key` for when you can only say which of two items goes first.
- `sort()` costs O(n log n) time and up to O(n) extra space.

**Know merge sort.** It is also how data larger than memory is sorted: sort chunks, write them out, merge them.

**Faster than O(n log n)?**
- *Quickselect:* if you only need the k-th item, split around a pivot and continue in one part. O(n) on average.
- *Counting sort:* if all values come from a small range, count them and write them out. O(n + range).

## Problems

| Problem | Function | Online | Asked at |
|---|---|---|---|
| [Sort by Parity](sort_by_parity.py) | `sort_by_parity` | [LeetCode 905](https://leetcode.com/problems/sort-array-by-parity/) Easy | - |
| [Sort by Multiple Keys](rank_students.py) | `rank_students` | [HackerRank](https://www.hackerrank.com/challenges/ctci-comparator-sorting/problem) Medium, similar | - |
| [Largest Number](largest_number.py) | `largest_number` | [LeetCode 179](https://leetcode.com/problems/largest-number/) Medium | Google, Meta, Flipkart |
| [Reorder Log Files](reorder_logs.py) | `reorder_logs` | [LeetCode 937](https://leetcode.com/problems/reorder-data-in-log-files/) Medium | Amazon, Meta |
| [Merge Sort](merge_sort.py) | `merge_sort` | [LeetCode 912](https://leetcode.com/problems/sort-an-array/) Medium | - |
| 🆕 [Quickselect](quickselect.py) | `quickselect` | [LeetCode 215](https://leetcode.com/problems/kth-largest-element-in-an-array/) Medium | - |
| 🆕 [Relative Sort (Counting Sort)](relative_sort.py) | `relative_sort` | [LeetCode 1122](https://leetcode.com/problems/relative-sort-array/) Easy | - |

*similar*: the same idea in another task. 🆕: added later.

Check your work from the repo root:

```bash
uv run pytest topics/12_sorting
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>sort_by_parity</code></summary>Two pointers from both ends; no real sort needed.</details>
<details><summary><code>rank_students</code></summary>One tuple key.</details>
<details><summary><code>largest_number</code></summary>For strings a and b, which is larger: a + b or b + a?</details>
<details><summary><code>reorder_logs</code></summary>split(' ', 1) separates the id from the content.</details>
<details><summary><code>merge_sort</code></summary>Split in half, sort each half, merge. You already wrote the merge in topic 03.</details>
<details><summary><code>quickselect</code></summary>Pick a random pivot and split into larger, equal and smaller. Only one of the three groups can hold the answer.</details>
<details><summary><code>relative_sort</code></summary>Counting sort: when the values come from a small range, count them and then write them out in order.</details>

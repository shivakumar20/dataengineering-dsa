# Two Pointers

**Spot it:** sorted input, pairs or triplets, palindromes, "in place", "O(1) space".

**Two shapes**
- *Towards each other:* start at both ends and move the one that can improve the answer.
- *Same direction:* `fast` reads, `slow` marks where to write next.

**Why it is allowed:** at every step you can prove that everything you skip cannot be the answer. In a sorted list, if the sum is too small, the left number is useless with *any* partner still available.

**Watch out:** `while left < right` for pairs, and skip repeated values if the answers must be unique. Sorting first costs O(n log n).

## Problems

| Problem | Function | Online | Asked at |
|---|---|---|---|
| [Two Sum in a Sorted List](two_sum_sorted.py) | `two_sum_sorted` | [LeetCode 167](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) Medium | - |
| [Remove Duplicates From a Sorted List](remove_duplicates_sorted.py) | `remove_duplicates_sorted` | [LeetCode 26](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) Easy | - |
| 🆕 [Merge Sorted Array](merge_in_place.py) | `merge_in_place` | [LeetCode 88](https://leetcode.com/problems/merge-sorted-array/) Easy | - |
| [3Sum](three_sum.py) | `three_sum` | [LeetCode 15](https://leetcode.com/problems/3sum/) Medium | Meta, Goldman Sachs |
| [Container With Most Water](max_area.py) | `max_area` | [LeetCode 11](https://leetcode.com/problems/container-with-most-water/) Medium | Meta, Goldman Sachs |
| [Sort Colors (Dutch Flag)](sort_colors.py) | `sort_colors` | [LeetCode 75](https://leetcode.com/problems/sort-colors/) Medium | Microsoft |
| 🆕 [Trapping Rain Water](trap_rain_water.py) | `trap_rain_water` | [LeetCode 42](https://leetcode.com/problems/trapping-rain-water/) Hard | - |

🆕: added later.

Check your work from the repo root:

```bash
uv run pytest topics/10_two_pointers
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>two_sum_sorted</code></summary>Sum too small: move left. Too big: move right.</details>
<details><summary><code>remove_duplicates_sorted</code></summary>slow marks the last distinct value; fast looks for the next one.</details>
<details><summary><code>merge_in_place</code></summary>From the front you would overwrite numbers you still need. Where is the free space?</details>
<details><summary><code>three_sum</code></summary>Sort, fix one number, then it is Two Sum on the rest. Skip equal neighbours.</details>
<details><summary><code>max_area</code></summary>Move the shorter line. Why can moving the taller one never help?</details>
<details><summary><code>sort_colors</code></summary>Three pointers: low, mid, high. After swapping with high, do not move mid yet.</details>
<details><summary><code>trap_rain_water</code></summary>The water above a bar depends on the highest bar on each side, and the lower of the two decides. Move the pointer on the lower side.</details>

# 🆕 Rare Patterns

**For data engineering: very low.** These six complete the list of known patterns. Do them last, out of curiosity, or not at all.

| Pattern | Spot it |
|---|---|
| String matching (KMP) | find a word inside a text in O(n + m) |
| Meet in the middle | all subsets, but n is about 40: too many for 2^n, fine for two halves of 2^20 |
| Mo's algorithm | many range questions, all known in advance, that prefix sums cannot answer |
| Segment tree | range questions *and* updates, O(log n) each |
| Fenwick tree | the same for sums and counts, with much less code |
| Bridges | a connection whose loss splits the network: a single point of failure |

Nobody invents these during an interview. Read about the technique first, close the page, then write it yourself.

## Problems

| Problem | Function | Online |
|---|---|---|
| [Find a Substring (KMP)](find_substring.py) | `find_substring` | [LeetCode 28](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) Easy |
| [Closest Subset Sum (Meet in the Middle)](closest_subset_sum.py) | `closest_subset_sum` | [LeetCode 1755](https://leetcode.com/problems/closest-subsequence-sum/) Hard |
| [Distinct Values in Ranges (Mo's Algorithm)](distinct_in_ranges.py) | `distinct_in_ranges` | [CSES 1734](https://cses.fi/problemset/task/1734) Hard |
| [Range Sum With Updates (Segment Tree)](range_sum_mutable.py) | `RangeSumMutable` | [LeetCode 307](https://leetcode.com/problems/range-sum-query-mutable/) Medium |
| [Count of Smaller Numbers After Self (Fenwick Tree)](count_smaller.py) | `count_smaller` | [LeetCode 315](https://leetcode.com/problems/count-of-smaller-numbers-after-self/) Hard |
| [Critical Connections (Bridges)](critical_connections.py) | `critical_connections` | [LeetCode 1192](https://leetcode.com/problems/critical-connections-in-a-network/) Hard |

Check your work from the repo root:

```bash
uv run pytest topics/38_rare_patterns
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>find_substring</code></summary>KMP: for each beginning of word, how long is the longest part that is both its start and its end? After a mismatch, continue from there.</details>
<details><summary><code>closest_subset_sum</code></summary>All sums of the left half, all sums of the right half. Sort one side and use bisect to find the best partner.</details>
<details><summary><code>distinct_in_ranges</code></summary>Keep one window with counts and move its ends from query to query. Mo's algorithm answers the queries in an order that keeps the moves short.</details>
<details><summary><code>RangeSumMutable</code></summary>A list of size 2n: the numbers in the second half, and tree[i] = tree[2i] + tree[2i + 1].</details>
<details><summary><code>count_smaller</code></summary>Go from right to left and count what you have seen. The tree answers 'how many seen numbers are smaller?'</details>
<details><summary><code>critical_connections</code></summary>Number the nodes in DFS order. What is the lowest number a node can reach without using the edge to its parent?</details>

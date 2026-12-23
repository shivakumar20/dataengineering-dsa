# Heap / Priority Queue

**Spot it:** "top k", "k-th largest", "closest", "merge sorted ...", "median of a stream".

**Idea:** a heap gives you the smallest item in O(1), and adds or removes in O(log n), without sorting everything.

- Python's `heapq` is a **min**-heap on a plain list. For a max-heap, push negated values.
- **Top k largest:** keep a *min*-heap of size k. Its root is the weakest member, so it is the one to replace. O(n log k) time, O(k) memory, so it works on endless streams.
- Tuples compare item by item; add a counter or index to break ties.
- `heapify` is O(n); `heappushpop` and `heapreplace` do two steps in one.

More on streams: [topic 24](../24_streaming_and_sampling/).

## Problems

| Problem | Function | Online | Asked at |
|---|---|---|---|
| [K-th Largest Element](kth_largest.py) | `kth_largest` | [LeetCode 215](https://leetcode.com/problems/kth-largest-element-in-an-array/) Medium | - |
| [Top K Frequent Elements](top_k_frequent.py) | `top_k_frequent` | [LeetCode 347](https://leetcode.com/problems/top-k-frequent-elements/) Medium | Google, Amazon, Meta, Microsoft, Flipkart, Uber |
| [Top K Frequent Words](top_k_words.py) | `top_k_words` | [LeetCode 692](https://leetcode.com/problems/top-k-frequent-words/) Medium | Amazon |
| [K Closest Points](k_closest.py) | `k_closest` | [LeetCode 973](https://leetcode.com/problems/k-closest-points-to-origin/) Medium | Amazon, Meta, Uber |
| [Merge K Sorted Lists](merge_k_sorted.py) | `merge_k_sorted` | [GFG](https://www.geeksforgeeks.org/problems/merge-k-sorted-arrays/1) Medium · [LeetCode 23](https://leetcode.com/problems/merge-k-sorted-lists/) Hard | Microsoft, Goldman Sachs |
| [Task Scheduler](least_interval.py) | `least_interval` | [LeetCode 621](https://leetcode.com/problems/task-scheduler/) Medium | Amazon, Flipkart, Uber |
| [Median of a Stream](median_finder.py) | `MedianFinder` | [LeetCode 295](https://leetcode.com/problems/find-median-from-data-stream/) Hard | Google, Uber |

Check your work from the repo root:

```bash
uv run pytest topics/16_heap
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>kth_largest</code></summary>Keep the k largest so far. Which of them do you need quick access to?</details>
<details><summary><code>top_k_frequent</code></summary>Count first, then find the top k of the counts.</details>
<details><summary><code>top_k_words</code></summary>One key covers both rules: (-count, word).</details>
<details><summary><code>k_closest</code></summary>You can compare squared distances; no sqrt needed.</details>
<details><summary><code>merge_k_sorted</code></summary>The heap holds one candidate per list: (value, list index, position).</details>
<details><summary><code>least_interval</code></summary>Always run the task with the most left. Or find a formula from the highest count.</details>
<details><summary><code>MedianFinder</code></summary>A max-heap for the lower half, a min-heap for the upper half, sizes within one.</details>

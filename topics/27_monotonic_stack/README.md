# 🆕 Monotonic Stack

**For data engineering: medium.** "When was the next higher price?" and "how many days since a new record?" are this pattern.

**Spot it:** "next greater / smaller", "how long until", "how far back", or removing items so that the rest is as small as possible.

**Idea:** keep a stack of items that are *still waiting for their answer*. When a new item beats the one on top, the top has found its answer: pop it, and look at the next one. Then push the new item.

Example, next greater in `[2, 1, 5]`: 2 waits, 1 waits, 5 answers them both.

The stack is always sorted, which is where the name comes from.

**Why O(n):** every item is pushed once and popped at most once.

**Watch out**
- Store the *index* when the answer is a distance.
- Decide what happens on equal values: pop or keep?
- Items left on the stack at the end never found an answer.

The deque version, for the maximum of every window, is `max_sliding_window` in [topic 14](../14_stack_and_queue/).

## Problems

| Problem | Function | Online |
|---|---|---|
| [Next Greater Element](next_greater.py) | `next_greater` | [GFG](https://www.geeksforgeeks.org/problems/next-larger-element-1587115620/1) Medium · [LeetCode 496](https://leetcode.com/problems/next-greater-element-i/) Easy, similar |
| [Daily Temperatures](daily_temperatures.py) | `daily_temperatures` | [LeetCode 739](https://leetcode.com/problems/daily-temperatures/) Medium |
| [Online Stock Span](stock_spanner.py) | `StockSpanner` | [LeetCode 901](https://leetcode.com/problems/online-stock-span/) Medium |
| [Remove K Digits](remove_k_digits.py) | `remove_k_digits` | [LeetCode 402](https://leetcode.com/problems/remove-k-digits/) Medium |
| [Largest Rectangle in a Histogram](largest_rectangle.py) | `largest_rectangle` | [LeetCode 84](https://leetcode.com/problems/largest-rectangle-in-histogram/) Hard |

*similar*: the same idea in another task.

Check your work from the repo root:

```bash
uv run pytest topics/27_monotonic_stack
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>next_greater</code></summary>Walk left to right. Who has been waiting for the number you are looking at?</details>
<details><summary><code>daily_temperatures</code></summary>Next Greater again, but the answer is a distance, so put indices on the stack.</details>
<details><summary><code>StockSpanner</code></summary>A day that was beaten will never be needed again. Give its days to the one that beat it.</details>
<details><summary><code>remove_k_digits</code></summary>A digit should go when a smaller one follows it. What if you still have removals left at the end?</details>
<details><summary><code>largest_rectangle</code></summary>For each bar as the lowest one: how far can it stretch left and right until something smaller stops it?</details>

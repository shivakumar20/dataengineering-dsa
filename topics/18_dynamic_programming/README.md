# Dynamic Programming

**Spot it:** "how many ways", "fewest / most", "is it possible", and brute force keeps solving the same smaller problem.

**Four questions, on paper, before any code**
1. What does `dp[i]` mean, in one sentence?
2. How does it follow from smaller answers?
3. What are the base cases?
4. Where is the final answer: `dp[n]` or `max(dp)`?

**Path to a solution:** plain recursion, add `@lru_cache`, turn it into a table, then keep only the values you still need.

DE rounds stay at easy to medium, so these are enough. For tables with two dimensions, go on to [topic 32](../32_dynamic_programming_2/).

## Problems

| Problem | Function | Online | Asked at |
|---|---|---|---|
| [Climbing Stairs](climb_stairs.py) | `climb_stairs` | [LeetCode 70](https://leetcode.com/problems/climbing-stairs/) Easy | Google, Microsoft |
| [House Robber](rob.py) | `rob` | [LeetCode 198](https://leetcode.com/problems/house-robber/) Medium | Flipkart |
| [Maximum Subarray](max_subarray.py) | `max_subarray` | [LeetCode 53](https://leetcode.com/problems/maximum-subarray/) Medium | Amazon, Flipkart |
| [Maximum Product Subarray](max_product.py) | `max_product` | [LeetCode 152](https://leetcode.com/problems/maximum-product-subarray/) Medium | - |
| [Coin Change](coin_change.py) | `coin_change` | [LeetCode 322](https://leetcode.com/problems/coin-change/) Medium | Google, Amazon, Flipkart, Goldman Sachs |
| [Word Break](word_break.py) | `word_break` | [LeetCode 139](https://leetcode.com/problems/word-break/) Medium | Google |
| [Longest Increasing Subsequence](length_of_lis.py) | `length_of_lis` | [LeetCode 300](https://leetcode.com/problems/longest-increasing-subsequence/) Medium | Flipkart |
| [Unique Paths](unique_paths.py) | `unique_paths` | [LeetCode 62](https://leetcode.com/problems/unique-paths/) Medium | Microsoft |

Check your work from the repo root:

```bash
uv run pytest topics/18_dynamic_programming
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>climb_stairs</code></summary>The last move came from step n-1 or n-2.</details>
<details><summary><code>rob</code></summary>Each house: skip it, or take it plus the best up to two houses back.</details>
<details><summary><code>max_subarray</code></summary>Best sum ending here: extend the previous one or start again?</details>
<details><summary><code>max_product</code></summary>A negative number turns the smallest product into the largest. Track both.</details>
<details><summary><code>coin_change</code></summary>If the last coin is c, what remains is amount - c.</details>
<details><summary><code>word_break</code></summary>dp[i]: can the first i characters be cut?</details>
<details><summary><code>length_of_lis</code></summary>dp[i] = best subsequence ending at i. For O(n log n), look up patience sorting.</details>
<details><summary><code>unique_paths</code></summary>Every cell is entered from above or from the left.</details>

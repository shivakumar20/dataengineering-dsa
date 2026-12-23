# 🆕 Dynamic Programming II

**For data engineering: medium to low.** Edit distance is worth it: fuzzy name matching works this way.

Do [topic 18](../18_dynamic_programming/) first. The same four questions apply, but the table now often has two dimensions.

| Family | Spot it | One cell means |
|---|---|---|
| 0/1 knapsack | every item at most once, with a limit | best result with the first i items and capacity c |
| Unbounded knapsack | items can be reused, "in how many ways" | ways to make amount a |
| Two sequences | compare or align two strings | answer for the first i and the first j letters |
| Palindromes | inside one string | is the part from i to j a palindrome? |
| States | "after selling you must wait a day" | best result while you are in each state |

**One row is often enough.** Then the direction of the inner loop matters:
- each item once: go through the capacities from *high to low*
- items can be reused: from *low to high*

**Watch out:** draw the table for a tiny input first, and give it an extra row and column for "nothing yet".

## Problems

| Problem | Function | Online |
|---|---|---|
| [0/1 Knapsack](knapsack.py) | `knapsack` | [GFG](https://www.geeksforgeeks.org/problems/0-1-knapsack-problem0945/1) Medium |
| [Partition Equal Subset Sum](can_partition.py) | `can_partition` | [LeetCode 416](https://leetcode.com/problems/partition-equal-subset-sum/) Medium |
| [Coin Change II](coin_combinations.py) | `coin_combinations` | [LeetCode 518](https://leetcode.com/problems/coin-change-ii/) Medium |
| [Longest Common Subsequence](longest_common_subsequence.py) | `longest_common_subsequence` | [LeetCode 1143](https://leetcode.com/problems/longest-common-subsequence/) Medium |
| [Edit Distance](edit_distance.py) | `edit_distance` | [LeetCode 72](https://leetcode.com/problems/edit-distance/) Medium |
| [Longest Palindromic Substring](longest_palindrome.py) | `longest_palindrome` | [LeetCode 5](https://leetcode.com/problems/longest-palindromic-substring/) Medium |
| [Best Time to Buy and Sell With Cooldown](max_profit_cooldown.py) | `max_profit_cooldown` | [LeetCode 309](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) Medium |

Check your work from the repo root:

```bash
uv run pytest topics/32_dynamic_programming_2
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>knapsack</code></summary>For every item and capacity: leave it, or take it and look up the best for the capacity that remains.</details>
<details><summary><code>can_partition</code></summary>Each group must reach half of the total. That is a knapsack asking 'can I fill it exactly?'</details>
<details><summary><code>coin_combinations</code></summary>Which loop goes outside, coins or amounts? One of them counts 1 + 2 and 2 + 1 twice.</details>
<details><summary><code>longest_common_subsequence</code></summary>If the last letters match, they belong to it. If not, drop one or the other. (diff tools use this.)</details>
<details><summary><code>edit_distance</code></summary>Look at the last letters. Equal: free. Different: 1 + the best of three smaller problems.</details>
<details><summary><code>longest_palindrome</code></summary>Every palindrome has a centre: a letter, or the gap between two letters. Grow from there.</details>
<details><summary><code>max_profit_cooldown</code></summary>Three states: holding a share, just sold, free to buy. How does each state follow from yesterday's?</details>

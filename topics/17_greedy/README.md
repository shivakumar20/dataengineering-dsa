# Greedy

**Spot it:** "fewest", "most", scheduling, one pass with a running best.

**Idea:** take the best-looking choice now and never undo it. It is only correct if you can argue that this choice never blocks a better total.

**Test yourself:** hunt for a counterexample. Coins [1, 3, 4] for amount 6: greedy takes 4+1+1, but 3+3 is better. Greedy fails, so use dynamic programming.

**Usual moves:** sort by the thing that limits you (end time, deadline, size), or carry one running value such as cheapest so far or furthest reachable.

## Problems

| Problem | Function | Online | Asked at |
|---|---|---|---|
| [Best Time to Buy and Sell](max_profit.py) | `max_profit` | [LeetCode 121](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) Easy | Amazon, Flipkart, Goldman Sachs |
| [Best Time to Buy and Sell II](max_profit_many.py) | `max_profit_many` | [LeetCode 122](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/) Medium | Flipkart, Goldman Sachs |
| [Activity Selection](max_activities.py) | `max_activities` | [GFG](https://www.geeksforgeeks.org/problems/activity-selection-1587115620/1) Medium | Flipkart |
| [Assign Cookies](assign_cookies.py) | `assign_cookies` | [LeetCode 455](https://leetcode.com/problems/assign-cookies/) Easy | - |
| [Jump Game](can_jump.py) | `can_jump` | [LeetCode 55](https://leetcode.com/problems/jump-game/) Medium | Amazon |
| [Gas Station](gas_station.py) | `gas_station` | [LeetCode 134](https://leetcode.com/problems/gas-station/) Medium | Uber |
| [Job Sequencing](job_sequencing.py) | `job_sequencing` | [GFG](https://www.geeksforgeeks.org/problems/job-sequencing-problem-1587115620/1) Medium | Flipkart |

Check your work from the repo root:

```bash
uv run pytest topics/17_greedy
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>max_profit</code></summary>On each day: what was the cheapest price before today?</details>
<details><summary><code>max_profit_many</code></summary>A long climb equals the sum of its daily steps.</details>
<details><summary><code>max_activities</code></summary>Which should come first: earliest start, shortest, or earliest end?</details>
<details><summary><code>assign_cookies</code></summary>Give the smallest cookie that works to the least greedy child.</details>
<details><summary><code>can_jump</code></summary>Track the furthest index reachable so far.</details>
<details><summary><code>gas_station</code></summary>If you run dry between a and b, no station between them can be the start either.</details>
<details><summary><code>job_sequencing</code></summary>Most profitable first, each in the latest free slot it allows.</details>

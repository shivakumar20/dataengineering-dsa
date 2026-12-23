# 🆕 Union-Find

**For data engineering: medium.** Entity resolution: two records share an email address, so they are the same customer.

**Spot it:** "groups", "are these two connected?", and connections that arrive one at a time.

**Idea:** every group has one leader. `find(x)` follows the arrows up to the leader. `union(a, b)` lets one leader point to the other.

**Two speed-ups** make every call almost O(1):
- *Path compression:* while searching, point nodes straight at their leader.
- *Union by size:* the smaller group joins the larger one.

**Union-find or DFS?** For one question about a finished graph, DFS is simpler. If connections keep arriving, use union-find.

**Watch out:** compare leaders, `find(a) == find(b)`. Comparing `parent[a] == parent[b]` is a classic bug.

Solve `UnionFind` first; the other problems can import it: `from union_find import UnionFind`. When you submit online, paste the class above your solution.

## Problems

| Problem | Function | Online |
|---|---|---|
| [Build Union-Find](union_find.py) | `UnionFind` | [GFG](https://www.geeksforgeeks.org/problems/disjoint-set-union-find/1) Medium, similar |
| [Number of Provinces](count_provinces.py) | `count_provinces` | [LeetCode 547](https://leetcode.com/problems/number-of-provinces/) Medium |
| [Redundant Connection](redundant_connection.py) | `redundant_connection` | [LeetCode 684](https://leetcode.com/problems/redundant-connection/) Medium |
| [Accounts Merge (Entity Resolution)](accounts_merge.py) | `accounts_merge` | [LeetCode 721](https://leetcode.com/problems/accounts-merge/) Medium |

*similar*: the same idea in another task.

Check your work from the repo root:

```bash
uv run pytest topics/31_union_find
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>UnionFind</code></summary>A list `parent` where leaders point to themselves. A loop in find() is safer than recursion.</details>
<details><summary><code>count_provinces</code></summary>Start with n groups. Which calls to union make the number go down?</details>
<details><summary><code>redundant_connection</code></summary>What is special about an edge whose two ends are already in the same group?</details>
<details><summary><code>accounts_merge</code></summary>Remember which account first used each email. Meeting it again joins the two accounts.</details>

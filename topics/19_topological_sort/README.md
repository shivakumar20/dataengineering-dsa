# Topological Sort (DAGs)

**Spot it:** dependencies, prerequisites, build order, "can this finish?". This is how Airflow and dbt decide what runs next.

**Kahn's algorithm**
1. For each node, count what it still waits for (its in-degree).
2. Put every node waiting for nothing in a queue.
3. Take one, add it to the order, and reduce the count of everything depending on it. Whatever reaches 0 joins the queue.
4. Fewer nodes processed than exist? There is a **cycle**.

Time and space: O(V + E).

**Watch out:** write the direction of one edge down in words before coding. `[a, b]` often means "a needs b", so the edge is b -> a.

Other graph questions: [topic 30](../30_graph_traversal/).

## Problems

| Problem | Function | Online | Asked at |
|---|---|---|---|
| [Course Schedule](can_finish.py) | `can_finish` | [LeetCode 207](https://leetcode.com/problems/course-schedule/) Medium | Google |
| [Course Schedule II](find_order.py) | `find_order` | [LeetCode 210](https://leetcode.com/problems/course-schedule-ii/) Medium | Google |
| [Parallel Courses](minimum_semesters.py) | `minimum_semesters` | [LeetCode 2050](https://leetcode.com/problems/parallel-courses-iii/) Hard, similar · [LeetCode 1136](https://leetcode.com/problems/parallel-courses/) Medium 🔒 | - |
| [Alien Dictionary](alien_order.py) | `alien_order` | [GFG](https://www.geeksforgeeks.org/problems/alien-dictionary/1) Hard · [LeetCode 269](https://leetcode.com/problems/alien-dictionary/) Hard 🔒 | - |

*similar*: the same idea in another task. 🔒: needs LeetCode Premium.

Check your work from the repo root:

```bash
uv run pytest topics/19_topological_sort
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>can_finish</code></summary>Count how many courses leave the queue.</details>
<details><summary><code>find_order</code></summary>Same algorithm; keep the order.</details>
<details><summary><code>minimum_semesters</code></summary>Empty the queue one full level at a time.</details>
<details><summary><code>alien_order</code></summary>Only the first difference between neighbouring words tells you something.</details>

# 🆕 Weighted Graphs

**For data engineering: low.** Do [topic 30](../30_graph_traversal/) first; this is for general coding rounds.

| Question | Algorithm |
|---|---|
| Cheapest path, no negative costs | Dijkstra: a heap of (cost so far, node) |
| Cheapest path with at most k stops | Bellman-Ford: go over all edges k + 1 times |
| Connect everything as cheaply as possible | minimum spanning tree: Prim (heap) or Kruskal (sorted edges + union-find) |
| All steps cost the same | plain BFS |

**Dijkstra in words:** always continue from the cheapest place you have not finished yet. When a node comes out of the heap for the first time, its cost is final. Why? Every other way there is already more expensive.

**Cost:** O(E log V).

**Watch out**
- The heap can still hold old, more expensive entries of a finished node. Skip them.
- With negative costs, Dijkstra gives wrong answers. Use Bellman-Ford.
- The "cost" does not have to be a sum. It can also be the largest step on the way.

## Problems

| Problem | Function | Online |
|---|---|---|
| [Network Delay Time](network_delay_time.py) | `network_delay_time` | [LeetCode 743](https://leetcode.com/problems/network-delay-time/) Medium |
| [Path With Minimum Effort](minimum_effort_path.py) | `minimum_effort_path` | [LeetCode 1631](https://leetcode.com/problems/path-with-minimum-effort/) Medium |
| [Cheapest Flights Within K Stops](cheapest_flight.py) | `cheapest_flight` | [LeetCode 787](https://leetcode.com/problems/cheapest-flights-within-k-stops/) Medium |
| [Min Cost to Connect All Points](min_cost_connect_points.py) | `min_cost_connect_points` | [LeetCode 1584](https://leetcode.com/problems/min-cost-to-connect-all-points/) Medium |

Check your work from the repo root:

```bash
uv run pytest topics/37_weighted_graphs
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>network_delay_time</code></summary>Dijkstra from start. The answer is the largest of the final times.</details>
<details><summary><code>minimum_effort_path</code></summary>Dijkstra, but the cost of a route is a maximum and not a sum.</details>
<details><summary><code>cheapest_flight</code></summary>Round r knows the best prices with at most r flights. Use a copy of last round's prices, or one round takes two flights.</details>
<details><summary><code>min_cost_connect_points</code></summary>Prim: grow one connected group, and always add the point that is cheapest to reach from it.</details>

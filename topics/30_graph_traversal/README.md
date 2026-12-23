# 🆕 Graph Traversal (BFS & DFS)

**For data engineering: medium.** "Which tables break if this one changes?" is a graph question.

**Spot it:** a grid with neighbours, "connected", "reachable", "fewest steps", "spreads".

| Question | Use |
|---|---|
| Can I reach it? How many separate groups? | DFS or BFS |
| Fewest steps, when all steps cost the same | BFS |
| It spreads from several places at once | BFS with all of them in the queue at the start |
| Steps with different costs | Dijkstra ([topic 37](../37_weighted_graphs/)) |
| What must run before what? | topological sort ([topic 19](../19_topological_sort/)) |

**First build the graph:** `neighbours = defaultdict(list)`. For a two-way connection, add both directions. In a grid you build nothing: the neighbours of a cell are the 4 (or 8) cells around it.

**BFS** uses a `deque`, **DFS** uses recursion or a list as a stack. Both need a `visited` set.

**Cost:** O(V + E), or O(rows * cols) on a grid.

**Watch out**
- Mark a node as visited when you *add* it to the queue, not when you take it out. Otherwise it is added many times.
- The graph may have several separate parts. Start from every node that is still unvisited.

[graph_node.py](graph_node.py) holds the node class for `clone_graph`.

## Problems

| Problem | Function | Online |
|---|---|---|
| [Flood Fill](flood_fill.py) | `flood_fill` | [LeetCode 733](https://leetcode.com/problems/flood-fill/) Easy |
| [Number of Islands](num_islands.py) | `num_islands` | [LeetCode 200](https://leetcode.com/problems/number-of-islands/) Medium |
| [Rotting Oranges](oranges_rotting.py) | `oranges_rotting` | [LeetCode 994](https://leetcode.com/problems/rotting-oranges/) Medium |
| [Shortest Path in a Grid](shortest_path_grid.py) | `shortest_path_grid` | [LeetCode 1091](https://leetcode.com/problems/shortest-path-in-binary-matrix/) Medium |
| [Downstream Tables (Data Lineage)](downstream_tables.py) | `downstream_tables` | [LeetCode 841](https://leetcode.com/problems/keys-and-rooms/) Medium, similar |
| [Is the Graph Bipartite?](is_bipartite.py) | `is_bipartite` | [LeetCode 785](https://leetcode.com/problems/is-graph-bipartite/) Medium |
| [Clone a Graph](clone_graph.py) | `clone_graph` | [LeetCode 133](https://leetcode.com/problems/clone-graph/) Medium |
| [Word Ladder](ladder_length.py) | `ladder_length` | [LeetCode 127](https://leetcode.com/problems/word-ladder/) Hard |

*similar*: the same idea in another task.

Check your work from the repo root:

```bash
uv run pytest topics/30_graph_traversal
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>flood_fill</code></summary>What happens when the new colour equals the old one?</details>
<details><summary><code>num_islands</code></summary>Every unvisited '1' is a new island. Visit all of it before you go on.</details>
<details><summary><code>oranges_rotting</code></summary>Start with all rotten oranges in the queue. One level of the BFS is one minute.</details>
<details><summary><code>shortest_path_grid</code></summary>All steps cost the same, so BFS finds the shortest path first.</details>
<details><summary><code>downstream_tables</code></summary>Build source -> targets, then collect everything you can reach.</details>
<details><summary><code>is_bipartite</code></summary>Give a node team A and its neighbours team B. When does that go wrong?</details>
<details><summary><code>clone_graph</code></summary>A dict from the old node to its copy. Create the copy before you visit the neighbours.</details>
<details><summary><code>ladder_length</code></summary>Words are nodes. Two words are neighbours if both fit the same pattern, such as 'c_t'.</details>

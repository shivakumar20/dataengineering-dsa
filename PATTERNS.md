# Which pattern is it?

Find the words of the question on the left, then open the topic. The order is a judgement for data engineering interviews, not a rule. Topics 23-38 are new (🆕).

## Learn first

| The question says... | Pattern | Topic |
|---|---|---|
| "duplicate", "how many", "group by", "pair that adds up to" | Hash map, counting | [09](topics/09_hashing/) |
| "longest / shortest subarray with...", "in the last 5 minutes" | Sliding window | [11](topics/11_sliding_window/) |
| sorted input, "in place", a pair or a triple | Two pointers | [10](topics/10_two_pointers/) |
| "rank", "arrange", a special order | Sorting with a key | [12](topics/12_sorting/) |
| start and end times, "overlap" | Merge intervals | [13](topics/13_intervals/) |
| "k largest", "k most frequent" | Top K with a heap | [16](topics/16_heap/) |
| "merge k sorted files" | K-way merge | [16](topics/16_heap/) `merge_k_sorted` |
| "median so far" | Two heaps | [16](topics/16_heap/) `MedianFinder` |
| sorted input, "first / last", "smallest value that works" | Modified binary search | [15](topics/15_binary_search/) |
| "sum from i to j", "add x to a whole range" | Prefix sum, difference array | [23](topics/23_prefix_sums/) |
| "does not fit in memory", "one pass", "approximately" | Streaming and sampling | [24](topics/24_streaming_and_sampling/) |
| "most / fewest", and one simple rule works at every step | Greedy | [17](topics/17_greedy/) |
| "follow these steps", walk through a table | Simulation, matrix | [20](topics/20_matrix/), [21](topics/21_data_engineering_projects/) |

## Learn next

| The question says... | Pattern | Topic |
|---|---|---|
| brackets, nested text, "undo" | Stack | [14](topics/14_stack_and_queue/) |
| "maximum of every window" | Monotonic queue | [14](topics/14_stack_and_queue/) `max_sliding_window` |
| "next greater", "how long until" | Monotonic stack | [27](topics/27_monotonic_stack/) |
| "in how many ways", "best total", and each step depends on earlier ones | 1D dynamic programming (Fibonacci) | [18](topics/18_dynamic_programming/) |
| a limit, and each item can be used once | 0/1 knapsack | [32](topics/32_dynamic_programming_2/) |
| "how similar are these two strings?" | DP on two sequences | [32](topics/32_dynamic_programming_2/) `edit_distance` |
| "palindrome" and "longest" | Palindrome DP | [32](topics/32_dynamic_programming_2/) `longest_palindrome` |
| "must run before", dependencies | Topological sort | [19](topics/19_topological_sort/) |
| "connected", "reachable", "fewest steps" | Graph BFS and DFS | [30](topics/30_graph_traversal/) |
| a grid with land and water | Islands | [30](topics/30_graph_traversal/) `num_islands` |
| "same group", links that arrive one by one | Union-find | [31](topics/31_union_find/) |
| parent and children, "depth", nested JSON | Tree DFS | [29](topics/29_trees/) |
| "level by level" | Tree BFS (level order) | [29](topics/29_trees/) `level_order` |
| "design a class that supports..." | Design a data structure | [25](topics/25_design_data_structures/) |
| keys that must stay sorted | Ordered set | [25](topics/25_design_data_structures/) `MyCalendar` |
| "turn it into text and back" | Serialize and deserialize | [25](topics/25_design_data_structures/) `StringCodec`, [29](topics/29_trees/) `TreeCodec` |
| "threads", "at the same time" | Multi-threading | [26](topics/26_concurrency/) |

## For general coding rounds

| The question says... | Pattern | Topic |
|---|---|---|
| "cycle", "middle", O(1) space | Fast and slow pointers | [28](topics/28_linked_lists/) |
| "reverse the list" | In-place reversal of a linked list | [28](topics/28_linked_lists/) |
| "all subsets", "all permutations" | Subsets | [33](topics/33_backtracking/) |
| "every way to", with rules to follow | Backtracking | [33](topics/33_backtracking/) |
| "deep copy" of linked objects | Clone | [30](topics/30_graph_traversal/) `clone_graph` |
| values from a small range, "faster than n log n" | Linear sorting | [12](topics/12_sorting/) `relative_sort` |
| "every number appears twice, except one" | Bitwise XOR | [34](topics/34_bits_and_maths/) |
| the numbers 1 to n, "missing", O(1) space | Cyclic sort | [35](topics/35_cyclic_sort/) |
| "words that start with..." | Trie | [36](topics/36_trie/) |
| "cheapest path", "connect everything cheaply" | Dijkstra, spanning tree | [37](topics/37_weighted_graphs/) |

## Rare

All in [38](topics/38_rare_patterns/), one problem each: string matching (KMP), meet in the middle, Mo's algorithm, segment tree, Fenwick tree (binary indexed tree), bridges.

## Left out on purpose

These belong to programming contests, so there is no topic for them. If you are curious, here is one problem for each:

| Pattern | Try |
|---|---|
| Interval DP | [LeetCode 312](https://leetcode.com/problems/burst-balloons/) Hard |
| Tree DP | [LeetCode 337](https://leetcode.com/problems/house-robber-iii/) Medium |
| Bitmask DP | [LeetCode 698](https://leetcode.com/problems/partition-to-k-equal-sum-subsets/) Medium |
| Digit DP | [LeetCode 233](https://leetcode.com/problems/number-of-digit-one/) Hard |
| Shortest paths between all pairs (Floyd-Warshall) | [LeetCode 1334](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/) Medium |
| Path that uses every edge once (Euler) | [LeetCode 332](https://leetcode.com/problems/reconstruct-itinerary/) Hard |
| Strongly connected components | [GFG](https://www.geeksforgeeks.org/problems/strongly-connected-components-kosarajus-algo/1) Medium |
| Maximum flow | [GFG](https://www.geeksforgeeks.org/problems/find-the-maximum-flow2126/1) Hard |
| Game theory | [LeetCode 877](https://leetcode.com/problems/stone-game/) Medium |
| Geometry | [LeetCode 149](https://leetcode.com/problems/max-points-on-a-line/) Hard |
| Matrix exponentiation | [CSES 1722](https://cses.fi/problemset/task/1722) |

## Checked against

Compared in December 2026 with the 41 patterns of [Grokking the Coding Interview](https://www.designgurus.io/course/grokking-the-coding-interview), the 18 groups of the [NeetCode roadmap](https://neetcode.io/roadmap) and the groups of [LeetCode 75](https://leetcode.com/studyplan/leetcode-75/). Each of them has a topic here.

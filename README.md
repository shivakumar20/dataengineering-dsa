# Python & DSA for Data Engineering

My hands-on preparation for data engineering interviews: Python fundamentals, the known coding patterns, and small data engineering projects. I write every solution myself, test it here, then submit it online.

- [PATTERNS.md](PATTERNS.md): which pattern fits which question
- [PROBLEMS.md](PROBLEMS.md): every problem with its LeetCode, GeeksforGeeks or HackerRank link
- [WORKFLOW.md](WORKFLOW.md): how I work, and the plan by week

## Progress

<!-- progress:start -->
**Total: 21 of 292 solved, 0 submitted online**

### Core track

| Topic | Progress | Solved | Submitted online |
| --- | --- | --- | --- |
| 01. [Loops & Conditions](topics/01_loops_and_conditions/) | ██████░░░░ | 12/20 | 0 |
| 02. [Strings](topics/02_strings/) | ████░░░░░░ | 9/19 | 0 |
| 03. [Lists](topics/03_lists/) | ░░░░░░░░░░ | 0/14 | 0 |
| 04. [Dictionaries](topics/04_dictionaries/) | ░░░░░░░░░░ | 0/15 | 0 |
| 05. [Sets](topics/05_sets/) | ░░░░░░░░░░ | 0/14 | 0 |
| 06. [Functions & Pythonic Code](topics/06_functions_and_pythonic_code/) | ░░░░░░░░░░ | 0/11 | 0 |
| 07. [Object-Oriented Python](topics/07_oop/) | ░░░░░░░░░░ | 0/3 | 0 |
| 08. [Complexity & Common Gotchas](topics/08_complexity_and_gotchas/) | ░░░░░░░░░░ | 0/8 | 0 |
| 09. [Hashing & Prefix Sums](topics/09_hashing/) | ░░░░░░░░░░ | 0/7 | 0 |
| 10. [Two Pointers](topics/10_two_pointers/) | ░░░░░░░░░░ | 0/7 | 0 |
| 11. [Sliding Window](topics/11_sliding_window/) | ░░░░░░░░░░ | 0/9 | 0 |
| 12. [Sorting & Custom Order](topics/12_sorting/) | ░░░░░░░░░░ | 0/7 | 0 |
| 13. [Intervals](topics/13_intervals/) | ░░░░░░░░░░ | 0/6 | 0 |
| 14. [Stack & Queue](topics/14_stack_and_queue/) | ░░░░░░░░░░ | 0/6 | 0 |
| 15. [Binary Search](topics/15_binary_search/) | ░░░░░░░░░░ | 0/9 | 0 |
| 16. [Heap / Priority Queue](topics/16_heap/) | ░░░░░░░░░░ | 0/7 | 0 |
| 17. [Greedy](topics/17_greedy/) | ░░░░░░░░░░ | 0/7 | 0 |
| 18. [Dynamic Programming](topics/18_dynamic_programming/) | ░░░░░░░░░░ | 0/8 | 0 |
| 19. [Topological Sort (DAGs)](topics/19_topological_sort/) | ░░░░░░░░░░ | 0/4 | 0 |
| 20. [Matrix](topics/20_matrix/) | ░░░░░░░░░░ | 0/4 | 0 |
| 21. [Data Engineering Mini-Projects](topics/21_data_engineering_projects/) | ░░░░░░░░░░ | 0/7 | 0 |

### More patterns

| Topic | Priority | Progress | Solved | Submitted online |
| --- | --- | --- | --- | --- |
| 23. [🆕 Prefix Sums & Difference Arrays](topics/23_prefix_sums/) | High | ░░░░░░░░░░ | 0/6 | 0 |
| 24. [🆕 Streaming & Sampling](topics/24_streaming_and_sampling/) | High | ░░░░░░░░░░ | 0/7 | 0 |
| 25. [🆕 Design a Data Structure](topics/25_design_data_structures/) | Medium | ░░░░░░░░░░ | 0/7 | 0 |
| 26. [🆕 Concurrency](topics/26_concurrency/) | Medium | ░░░░░░░░░░ | 0/4 | 0 |
| 27. [🆕 Monotonic Stack](topics/27_monotonic_stack/) | Medium | ░░░░░░░░░░ | 0/5 | 0 |
| 28. [🆕 Linked Lists & Fast/Slow Pointers](topics/28_linked_lists/) | Low | ░░░░░░░░░░ | 0/9 | 0 |
| 29. [🆕 Trees](topics/29_trees/) | Medium to low | ░░░░░░░░░░ | 0/10 | 0 |
| 30. [🆕 Graph Traversal (BFS & DFS)](topics/30_graph_traversal/) | Medium | ░░░░░░░░░░ | 0/8 | 0 |
| 31. [🆕 Union-Find](topics/31_union_find/) | Medium | ░░░░░░░░░░ | 0/4 | 0 |
| 32. [🆕 Dynamic Programming II](topics/32_dynamic_programming_2/) | Medium to low | ░░░░░░░░░░ | 0/7 | 0 |
| 33. [🆕 Backtracking & Subsets](topics/33_backtracking/) | Low | ░░░░░░░░░░ | 0/8 | 0 |
| 34. [🆕 Bits & Maths](topics/34_bits_and_maths/) | Low | ░░░░░░░░░░ | 0/7 | 0 |
| 35. [🆕 Cyclic Sort](topics/35_cyclic_sort/) | Low | ░░░░░░░░░░ | 0/4 | 0 |
| 36. [🆕 Trie (Prefix Tree)](topics/36_trie/) | Low | ░░░░░░░░░░ | 0/4 | 0 |
| 37. [🆕 Weighted Graphs](topics/37_weighted_graphs/) | Low | ░░░░░░░░░░ | 0/4 | 0 |
| 38. [🆕 Rare Patterns](topics/38_rare_patterns/) | Very low | ░░░░░░░░░░ | 0/6 | 0 |
<!-- progress:end -->

Theory and mock interviews: [22. Interview Theory](topics/22_interview_theory/)

## How it is organised

Each folder in [`topics/`](topics/) contains:

- `README.md`: short notes, when to use the pattern, and hints
- one file per problem (or per group of small warm-ups) with the task, the online link and my solution
- one `test_*.py` file that checks them

The core track builds up step by step: warm-ups (01-05), core Python (06-08), patterns (09-20), projects (21), theory (22). Topics 23-38, marked 🆕, were added later and cover the other patterns. Their priority says how useful they are for data engineering interviews; it is a judgement, not a rule. [PROBLEMS.md](PROBLEMS.md) also marks the 11 problems that were added to topics 10-15.

## Run it

Needs [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest                               # everything
uv run pytest topics/09_hashing             # one topic
uv run pytest topics/09_hashing -k two_sum  # one problem
uv run python progress.py                   # update the tables here and in PROBLEMS.md
```

Unsolved problems show as *skipped*, so a failure always means a bug.

# Dictionaries

If you learn one structure deeply, make it this one: counting, grouping and lookups are most of a DE coding round.

**Know before you start**
- Lookup, insert and delete are O(1) on average. Keys must be hashable (no lists).
- `d[key]` raises `KeyError`; `d.get(key, default)` does not.
- `Counter(items)` counts; `defaultdict(list)` groups.
- Dicts keep insertion order. `sorted(d.items(), key=lambda kv: kv[1])` sorts by value.
- `d1 | d2` merges; the right side wins.

Write each count by hand first, then once more with `Counter`.

## Problems

| Problem | File | Online |
|---|---|---|
| `count_items` | [dict_counting.py](dict_counting.py) | [GFG](https://www.geeksforgeeks.org/problems/frequency-of-array-elements-1587115620/1) Easy, similar |
| `word_frequency` | [dict_counting.py](dict_counting.py) | [HackerRank](https://www.hackerrank.com/challenges/word-order/problem) Medium, similar |
| `most_frequent` | [dict_counting.py](dict_counting.py) | [GFG](https://www.geeksforgeeks.org/problems/maximum-occuring-character-1587115620/1) Easy |
| `first_unique_char` | [dict_counting.py](dict_counting.py) | [LeetCode 387](https://leetcode.com/problems/first-unique-character-in-a-string/) Easy |
| `group_by_length` | [dict_counting.py](dict_counting.py) | [LeetCode 1451](https://leetcode.com/problems/rearrange-words-in-a-sentence/) Medium, similar |
| `dict_from_lists` | [dict_operations.py](dict_operations.py) | [GFG](https://www.geeksforgeeks.org/problems/intro-to-dictionary-python/1) Easy |
| `invert_dict` | [dict_operations.py](dict_operations.py) | - |
| `invert_dict_grouped` | [dict_operations.py](dict_operations.py) | [LeetCode 1282](https://leetcode.com/problems/group-the-people-given-the-group-size-they-belong-to/) Medium, similar |
| `merge_sum` | [dict_operations.py](dict_operations.py) | [LeetCode 2363](https://leetcode.com/problems/merge-similar-items/) Easy, similar |
| `sort_by_value` | [dict_operations.py](dict_operations.py) | [LeetCode 2418](https://leetcode.com/problems/sort-the-people/) Easy, similar |
| `without_key` | [dict_operations.py](dict_operations.py) | - |
| `is_empty_dict` | [dict_queries.py](dict_queries.py) | - |
| `common_keys` | [dict_queries.py](dict_queries.py) | [LeetCode 599](https://leetcode.com/problems/minimum-index-sum-of-two-lists/) Easy, similar |
| `has_unique_values` | [dict_queries.py](dict_queries.py) | [LeetCode 1207](https://leetcode.com/problems/unique-number-of-occurrences/) Easy, similar |
| `key_of_max` | [dict_queries.py](dict_queries.py) | [LeetCode 2404](https://leetcode.com/problems/most-frequent-even-element/) Easy, similar |

*similar*: the same idea in another task.

Check your work from the repo root:

```bash
uv run pytest topics/04_dictionaries
```

# Lists

**Know before you start**

| Operation | Cost |
|---|---|
| index, `append`, `pop()` | O(1) |
| `pop(0)`, `insert(0, x)`, `x in lst`, `remove(x)` | O(n) |
| slice of k items | O(k) |
| `sort()` / `sorted()` | O(n log n) |

- `b = a` is a second name for the *same* list. Use `a.copy()` or `a[:]` for a new one.
- `lst.sort()` changes the list and returns `None`; `sorted(lst)` returns a new list.
- Never remove items from a list while looping over it. Build a new one.
- For in-place work, think of a *write position* that trails the read position.

## Problems

| Problem | File | Online |
|---|---|---|
| `second_largest` | [list_basics.py](list_basics.py) | [GFG](https://www.geeksforgeeks.org/problems/second-largest3735/1) Easy |
| `is_sorted` | [list_basics.py](list_basics.py) | [GFG](https://www.geeksforgeeks.org/problems/check-if-an-array-is-sorted0701/1) Easy |
| `only_evens` | [list_basics.py](list_basics.py) | [GFG](https://www.geeksforgeeks.org/problems/count-odd-even/1) Basic, similar |
| `remove_value` | [list_basics.py](list_basics.py) | [LeetCode 27](https://leetcode.com/problems/remove-element/) Easy |
| `flatten` | [list_basics.py](list_basics.py) | [LeetCode 566](https://leetcode.com/problems/reshape-the-matrix/) Easy, similar |
| `flatten_deep` | [list_basics.py](list_basics.py) | [LeetCode 341](https://leetcode.com/problems/flatten-nested-list-iterator/) Medium, similar |
| `chunk` | [list_basics.py](list_basics.py) | [HackerRank](https://www.hackerrank.com/challenges/text-wrap/problem) Easy, similar |
| `reverse_list` | [list_rearranging.py](list_rearranging.py) | [LeetCode 344](https://leetcode.com/problems/reverse-string/) Easy |
| `rotate_right` | [list_rearranging.py](list_rearranging.py) | [LeetCode 189](https://leetcode.com/problems/rotate-array/) Medium |
| `move_zeroes` | [list_rearranging.py](list_rearranging.py) | [LeetCode 283](https://leetcode.com/problems/move-zeroes/) Easy |
| `merge_sorted` | [list_rearranging.py](list_rearranging.py) | [LeetCode 2570](https://leetcode.com/problems/merge-two-2d-arrays-by-summing-values/) Easy, similar |
| `missing_number` | [list_searching.py](list_searching.py) | [GFG](https://www.geeksforgeeks.org/problems/missing-number-in-array1416/1) Easy |
| `majority_element` | [list_searching.py](list_searching.py) | [LeetCode 169](https://leetcode.com/problems/majority-element/) Easy |
| `product_except_self` | [list_searching.py](list_searching.py) | [LeetCode 238](https://leetcode.com/problems/product-of-array-except-self/) Medium |

*similar*: the same idea in another task.

Check your work from the repo root:

```bash
uv run pytest topics/03_lists
```

## Hints

Try for 20 minutes first, then open one.

<details><summary><code>flatten_deep</code></summary>Recursion: if an item is a list, flatten it too.</details>
<details><summary><code>majority_element</code></summary>Boyer-Moore: keep a candidate and a counter; different values cancel each other out.</details>
<details><summary><code>product_except_self</code></summary>Answer = product of everything to the left x everything to the right. Two passes.</details>
